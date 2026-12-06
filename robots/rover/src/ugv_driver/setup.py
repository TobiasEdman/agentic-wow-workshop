from setuptools import find_packages, setup

package_name = 'ugv_driver'

setup(
    name=package_name,
    version='0.5.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools', 'pyserial'],
    zip_safe=True,
    maintainer='agentic-wow-workshop maintainers',
    maintainer_email='maintainers@example.invalid',
    description='AGPL-clean ROS2 driver for the Waveshare UGV Rover PT (JSON-over-UART).',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'ugv_driver_node = ugv_driver.ugv_driver_node:main',
            'ugv_calibrate = ugv_driver.calibrate:main',
        ],
    },
)
