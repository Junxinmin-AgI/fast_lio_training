from setuptools import setup

package_name = 'fast_lio_bringup'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/fast_lio_bringup.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=False,
    maintainer='training-bot',
    maintainer_email='training@example.com',
    description='Delayed rosbag playback triggering Fast-LIO SLAM',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'bag_trigger_node = fast_lio_bringup.bag_trigger_node:main',
            'generate_sample_data = fast_lio_bringup.generate_sample_data:main',
        ],
    },
)

