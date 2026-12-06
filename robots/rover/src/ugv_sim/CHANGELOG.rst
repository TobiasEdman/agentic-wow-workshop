^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package ugv_sim
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

0.3.0 (2026-11-08)
------------------
* The bridge carries the rover's true pose from Gazebo to ``/ground_truth/odom`` (``nav_msgs/Odometry``), for comparing odometry with ground truth (task 0050).

0.2.0 (2026-11-08)
------------------
* ``mock_esp32`` sends the rover's T=1001 feedback at about 20 Hz, made by the new ``ugv_sim.feedback`` from the driven wheel joints on ``/joint_states`` and the IMU on ``/imu``: ``L``/``R`` in m/s, whole encoder counts ``odl``/``odr`` (0.0101 and 0.0099 m per count), ``ax``..``gz`` in 16-bit counts (1 g in 8440, the gyro with the rover's bias at rest) with Gaussian noise, and ``v``. No magnetometer. Timing jitter and UART-style bursts are on and seeded, and never scheduled so far apart that the driver's odometry skips a step; ``bursts:=false`` sends at a steady rate. A client that stops reading is dropped after ``send_timeout_sec`` (0.02 s), short enough that the others' feed stays under that limit meanwhile. Every scale, noise and timing setting is a parameter (task 0049).
* ``diff_drive_controller`` no longer broadcasts ``odom -> base_link`` (``enable_odom_tf: false``): ``ugv_driver`` does, from that feedback, as on the rover. ``/diff_drive_controller/odom`` stays.
* ``package.xml`` declares ``trajectory_msgs``, already imported, and ``rcl_interfaces``.

0.1.0
-----
* Gazebo Harmonic simulation with the rover's URDF, ros2_control drive and pan-tilt controllers, LiDAR and IMU bridged, four floor-plan worlds (in the source repository; not published here), and ``mock_esp32``, which turns the driver's T=1 and T=141 commands into controller commands.
