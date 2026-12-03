"""Namespaced ROS 2 control & safety supervisor node (/br or /tr)."""

from geometry_msgs.msg import Twist, TwistStamped
from std_msgs.msg import String
from std_srvs.srv import Trigger
import rclpy
from rclpy.node import Node

from .adapters import BR27ControlAdapter, ControlBackend, TR27ControlAdapter
from .safety import SafetyState
from .validation import CommandSource, CommandValidationError, RobotCommand


class RosGzBridgeBackend(ControlBackend):
    """Publishes accepted commands to ROS topics bridged into Gazebo Harmonic."""

    def __init__(self, node: Node, cmd_vel_pub) -> None:
        self._node = node
        self._cmd_vel_pub = cmd_vel_pub

    def apply_base_velocity(self, vx_m_s: float, vy_m_s: float, wz_rad_s: float) -> None:
        msg = Twist()
        msg.linear.x = float(vx_m_s)
        msg.linear.y = float(vy_m_s)
        msg.angular.z = float(wz_rad_s)
        self._cmd_vel_pub.publish(msg)

    def apply_joint_targets(self, joint_targets: dict[str, float]) -> None:
        pass  # Joint bridges wired per-robot in Checkpoint 8/10

    def apply_vacuum(self, active: bool) -> None:
        pass

    def emergency_stop_zero(self) -> None:
        self.apply_base_velocity(0.0, 0.0, 0.0)


class RobotControlNode(Node):
    """Independent namespaced control node for BR-27 (/br) or TR-27 (/tr)."""

    def __init__(self, robot_id: str) -> None:
        super().__init__(f"{robot_id}_control_node", namespace=f"/{robot_id}")
        self.robot_id = robot_id
        self.gz_cmd_pub = self.create_publisher(Twist, "gz/cmd_vel", 10)
        self.safety_pub = self.create_publisher(String, "safety_state", 10)
        backend = RosGzBridgeBackend(self, self.gz_cmd_pub)
        self.adapter = BR27ControlAdapter(backend) if robot_id == "br" else TR27ControlAdapter(backend)

        self.create_subscription(TwistStamped, "cmd_vel", self._on_cmd_vel, 10)
        self.create_service(Trigger, "arm", self._on_arm)
        self.create_service(Trigger, "estop", self._on_estop)
        self.create_service(Trigger, "reset_safety", self._on_reset_safety)
        self.create_timer(0.1, self._publish_state)

    def _now_s(self) -> float:
        return self.get_clock().now().nanoseconds * 1e-9

    def _on_cmd_vel(self, msg: TwistStamped) -> None:
        now_s = self._now_s()
        stamp_s = msg.header.stamp.sec + msg.header.stamp.nanosec * 1e-9
        if stamp_s == 0.0:
            stamp_s = now_s
        cmd = RobotCommand(
            robot_id=self.robot_id,
            source=CommandSource.TELEOP,
            timestamp_s=stamp_s,
            vx_m_s=msg.twist.linear.x,
            vy_m_s=msg.twist.linear.y,
            wz_rad_s=msg.twist.angular.z,
        )
        try:
            self.adapter.process_command(cmd, now_s)
        except (CommandValidationError, RuntimeError):
            pass

    def _on_arm(self, _req, resp):
        ok, msg = self.adapter.arm(self._now_s())
        resp.success = ok
        resp.message = msg
        return resp

    def _on_estop(self, _req, resp):
        self.adapter.trigger_estop(self._now_s(), "ROS service /estop")
        resp.success = True
        resp.message = SafetyState.ESTOP_ACTIVE.value
        return resp

    def _on_reset_safety(self, _req, resp):
        self.adapter.supervisor.release_estop_input()
        ok, msg = self.adapter.reset_safety(self._now_s())
        resp.success = ok
        resp.message = msg
        return resp

    def _publish_state(self) -> None:
        m = String()
        m.data = self.adapter.supervisor.state.value
        self.safety_pub.publish(m)


def main() -> None:
    rclpy.init()
    node = RobotControlNode("tr")
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()
