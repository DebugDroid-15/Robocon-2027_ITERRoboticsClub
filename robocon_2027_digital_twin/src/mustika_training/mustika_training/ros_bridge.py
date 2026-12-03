"""Optional ROS 2 training telemetry bridge."""

try:
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import String
    _ROS_AVAILABLE = True
except ImportError:  # pragma: no cover
    _ROS_AVAILABLE = False
    Node = object  # type: ignore


class TrainingRosNode(Node):  # pragma: no cover
    """Publishes /training/session_state, /training/exercise_state, /training/evaluation."""

    def __init__(self) -> None:
        if not _ROS_AVAILABLE:
            raise RuntimeError("rclpy not available")
        super().__init__("mustika_training_node")
        self.session_pub = self.create_publisher(String, "/training/session_state", 10)
        self.exercise_pub = self.create_publisher(String, "/training/exercise_state", 10)
        self.eval_pub = self.create_publisher(String, "/training/evaluation", 10)

    def publish_state(self, session_state: str, exercise_id: str, eval_status: str) -> None:
        s1, s2, s3 = String(), String(), String()
        s1.data = session_state
        s2.data = exercise_id
        s3.data = eval_status
        self.session_pub.publish(s1)
        self.exercise_pub.publish(s2)
        self.eval_pub.publish(s3)
