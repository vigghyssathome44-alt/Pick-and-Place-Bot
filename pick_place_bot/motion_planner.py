import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
from trajectory_msgs.msg import JointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint
from builtin_interfaces.msg import Duration
import time


class MotionPlanner(Node):

    def __init__(self):
        super().__init__('motion_planner')

        self.get_logger().info("Improved Motion Planner Started")

        self.publisher_ = self.create_publisher(
            JointTrajectory,
            '/panda_arm_controller/joint_trajectory',
            10
        )

        self.sub = self.create_subscription(
            Point,
            '/detected_object',
            self.on_object_detected,
            10
        )

        self.already_executed = False

        time.sleep(2)
        
    def pixel_to_world(self, px, py, img_width=640, img_height=480):
        """
        Convert pixel coordinates to approximate robot world coordinates.
        """
        # Camera field of view
        fov_x = 1.2
        fov_y = 0.9

        # Normalize pixel coordinates
        norm_x = (px / img_width) - 0.5
        norm_y = (py / img_height) - 0.5

        # Convert to world coordinates
        world_x = 0.4 + (norm_x * fov_x)
        world_y = 0.0 + (norm_y * fov_y)
        world_z = 0.05

        return world_x, world_y, world_z

    def on_object_detected(self, msg):
        if self.already_executed:
            return

        self.already_executed = True

        # Convert pixel to world coordinates
        wx, wy, wz = self.pixel_to_world(msg.x, msg.y)

        self.get_logger().info(
            f'World coordinates: ({wx:.2f}, {wy:.2f}, {wz:.2f})'
        )

        # Simulated approach motion
        self.get_logger().info('Moving above detected object')

        self.send_position(
            [0.2, -0.4, 0.1, -1.7, 0.1, 1.4, 0.8],
            3
        )

        time.sleep(4)

        self.get_logger().info('Moving to detected object')

        self.send_position(
            [0.3, -0.6, 0.2, -2.0, 0.2, 1.6, 1.0],
            3
        )

        time.sleep(4)

        self.get_logger().info('Pick complete (simulated)')

        self.get_logger().info('Moving to place location')

        self.send_position(
            [-0.3, -0.3, -0.2, -1.8, -0.1, 1.2, 0.3],
            3
        )

        time.sleep(4)

        self.get_logger().info('Place complete')

    def send_position(self, positions, duration_sec):
        traj = JointTrajectory()

        traj.joint_names = [
            'panda_joint1',
            'panda_joint2',
            'panda_joint3',
            'panda_joint4',
            'panda_joint5',
            'panda_joint6',
            'panda_joint7'
        ]

        point = JointTrajectoryPoint()
        point.positions = positions
        point.time_from_start = Duration(sec=duration_sec)

        traj.points.append(point)
        self.publisher_.publish(traj)

    def run_sequence(self):
        # HOME
        self.get_logger().info("Moving to HOME")
        self.send_position(
            [0.0, -0.3, 0.0, -1.5, 0.0, 1.2, 0.5],
            3
        )
        time.sleep(4)

        # POSITION 1
        self.get_logger().info("Moving to POSITION 1")
        self.send_position(
            [0.5, -0.5, 0.3, -2.0, 0.2, 1.5, 1.0],
            3
        )
        time.sleep(4)

        # POSITION 2
        self.get_logger().info("Moving to POSITION 2")
        self.send_position(
            [-0.5, -0.2, -0.3, -1.8, -0.2, 1.3, 0.2],
            3
        )
        time.sleep(4)

        # RETURN HOME
        self.get_logger().info("Returning HOME")
        self.send_position(
            [0.0, -0.3, 0.0, -1.5, 0.0, 1.2, 0.5],
            3
        )

        self.get_logger().info("Motion sequence complete")


def main(args=None):
    rclpy.init(args=args)
    node = MotionPlanner()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
