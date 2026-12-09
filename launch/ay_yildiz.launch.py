from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        Node(
            package='ay_yildiz',
            executable='rota_node',
            output='screen'
        ),

        Node(
            package='ay_yildiz',
            executable='yildiz_node',
            output='screen',
            parameters=[{'use_sim_time': True}]
        ),

        Node(
            package='ay_yildiz',
            executable='hilal_node',
            output='screen',
            parameters=[{'use_sim_time': True}]
        )

    ])

