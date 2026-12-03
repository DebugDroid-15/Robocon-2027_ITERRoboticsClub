"""Optional ROS 2 referee node interface (isolated from robot autonomy)."""

try:
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import Int32, String
    _ROS_AVAILABLE = True
except ImportError:  # pragma: no cover
    _ROS_AVAILABLE = False
    Node = object  # type: ignore


class RefereeRosNode(Node):  # pragma: no cover
    """Publishes /match/state, /match/clock, /match/score and subscribes to robot match events."""

    def __init__(self, referee_engine) -> None:
        if not _ROS_AVAILABLE:
            raise RuntimeError("rclpy not available in current Python environment")
        super().__init__("mustika_referee_node")
        self.referee = referee_engine
        self.state_pub = self.create_publisher(String, "/match/state", 10)
        self.clock_pub = self.create_publisher(String, "/match/clock", 10)
        self.score_pub = self.create_publisher(Int32, "/match/score", 10)
        self.decision_pub = self.create_publisher(String, "/match/referee_decisions", 10)
        self.create_subscription(String, "/br/match_events", lambda msg: None, 10)
        self.create_subscription(String, "/tr/match_events", lambda msg: None, 10)
        self.publish_status()

    def publish_status(self) -> None:
        s = String()
        s.data = self.referee.match.state.value
        self.state_pub.publish(s)

        c = String()
        c.data = f"{self.referee.match.clock.elapsed_s:.2f}/{self.referee.match.clock.duration_s:.2f}"
        self.clock_pub.publish(c)

        sc = Int32()
        sc.data = int(self.referee.scoring.total_score)
        self.score_pub.publish(sc)
