from setuptools import setup

package_name = 'my_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],  # ← ESTO
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='andres',
    maintainer_email='andres@virtualbox',
    description='Paquete ROS2 turtlesim',
    license='Apache 2.0',
    entry_points={
        'console_scripts': [
            'turtle_controller = my_package.turtle_controller:main',
        ],
    },
)

