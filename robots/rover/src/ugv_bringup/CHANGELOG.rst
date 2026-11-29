^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package ugv_bringup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

0.4.0 (2026-11-08)
------------------
* ``sim.launch.py`` loads the driver's calibration from ``calibration_file``, by default the new ``config/sim_calibration.yaml``: the scales the mock ESP32 sends its feedback with (a test keeps them equal), so in sim the driver publishes Imu, odometry and ``odom -> base_link`` as on a calibrated rover. ``bursts:=false`` reaches the mock, for recordings that ``ugv_calibrate`` can read (task 0049).

0.3.0 (2026-11-07)
------------------
* ``hardware.launch.py`` loads the driver's calibration from ``calibration_file`` (default ``config/calibration.yaml``, which holds none yet), the file ``ugv_calibrate params`` writes, so the driver publishes Imu and Odometry once the rover is calibrated (task 0048).

0.2.0 (2026-11-06)
------------------
* ``lidar.launch.py`` runs the D500 LiDAR through ``ldlidar_stl_ros2`` (v3.0.3, pinned in ``ugv.repos``) as an LDROBOT LD19 on ``lidar_port`` (default ``/dev/ttyACM0``) at 230400 baud, publishing ``/scan`` in ``base_lidar_link``. ``camera.launch.py`` runs the OAK-D Lite through ``depthai_ros_driver``'s camera launch (2.12.2, in ``deploy/rover-env``) as ``OAK-D-LITE`` under ``3d_camera_link``, in the ``camera`` namespace, with ``config/oak_d_lite.yaml``: RGBD and IMU, without the driver's default MobileNet detector and without IR (task 0047).
* ``hardware.launch.py`` also runs ``robot_state_publisher`` with ``ugv_description``'s URDF, so the fixed sensor frames join ``base_link``; the wheels and the pan-tilt wait for joint states. It includes the sensor launches behind ``lidar:=true`` (``lidar_port:=``) and ``camera:=true``, both off until they have run on the rover.

0.1.1 (2026-11-03)
------------------
* ``hardware.launch.py`` defaults ``serial_port`` to ``/dev/ttyTHS1``, the Jetson header UART on JetPack 6, instead of the Raspberry Pi name ``/dev/serial0``. Waveshare's host app uses ``/dev/ttyTHS0``; ``scripts/rover/inventory.sh`` reports which node exists, and ``serial_port:=`` overrides the default. ``sim.launch.py`` is unaffected: it always passes its own ``socket://`` URL (task 0017).
