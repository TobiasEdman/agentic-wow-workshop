^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package ugv_driver
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

0.5.0 (2026-11-07)
------------------
* Once calibrated, the driver publishes ``sensor_msgs/Imu`` on ``~/imu`` (``base_imu_link``; accelerometer and gyro scaled, no orientation) and wheel odometry, ``nav_msgs/Odometry`` on ``~/odom`` (``odom`` -> ``base_link``, from ``odl``/``odr``, the metres per count and the effective track width), and with ``publish_odom_tf`` (default true) broadcasts that transform. Each stays off, with one log line, until its scale parameters are set (task 0048).
* The gyro bias is estimated over the first ``gyro_bias_window_sec`` (2 s) while the encoders show the rover standing, and taken from ``gyro_bias_x``/``_y``/``_z`` if it moves first; Imu starts once it is known. An encoder step faster than the rover can drive (a counter reset) is skipped and logged, not integrated.
* ``ugv_calibrate params`` turns saved ``straight`` and ``turn`` results into a ugv_driver parameter file (mean over runs, notes on runs that disagree or a flipped gyro axis), refusing results it cannot use; it never overwrites a file.

0.4.0 (2026-11-06)
------------------
* ``ugv_calibrate`` derives the scales of the raw T=1001 feedback (task 0046). ``record`` writes ``~/feedback/raw`` as JSON lines and never overwrites a file. ``straight`` takes a run over a measured distance and gives metres per count for ``odl`` and ``odr``, the unit of ``L`` and ``R``, the speed against the commanded T=1 value, and, from the still segment before the run, accelerometer counts per g and the gyro bias. ``turn`` takes a turn in place by a measured angle and gives the gyro scale and, with the encoder scales, the effective track width. ``mag`` takes a slow full turn and gives the magnetometer's hard-iron offset from a least-squares circle fit. The motion is where the encoders have moved more than 2 % of the run from their start and end values, so jitter at rest does not move it. A recording it cannot use (no motion, a counter reset, stamps that stall or jump, a pause mid-run, a second motion after the run, a recording stopped before the rover stood still, a tilted turn, a partial circle) exits 1 with the reason. ``record`` keeps whatever it wrote, even when it ends in an error, and removes only an empty file. Only ``record`` needs ROS. The procedure is in ``docs/hardware/bringup.md``, section 8.

0.3.0 (2026-11-06)
------------------
* Every T=1001 feedback message's numeric fields are published unchanged on ``~/feedback/raw`` (``diagnostic_msgs/DiagnosticArray``), for calibrating the wheel, IMU and encoder scales. The units are not converted; ``sensor_msgs/Imu`` and ``nav_msgs/Odometry`` follow once the scales are measured (task 0039).
* The pack voltage is published on ``~/battery`` (``sensor_msgs/BatteryState``), with a warning at most every 10 s below ``battery_low_voltage`` (task 0027, released here).
* A feedback handler that raises no longer ends the link: the message is dropped and the failure logged once per run of failures, so feedback and reconnects continue (task 0028, released here).
* Ctrl-C stops the node without a double-shutdown traceback (task 0029, released here).

0.2.0 (2026-11-03)
------------------
* The serial link is opened on a background thread and retried with backoff (0.1 s doubling to 2 s) for up to the new ``connect_timeout_sec`` parameter (default 30 s; 0 = one attempt), and reopened under the same bound after a read or write failure. Commands sent while no link is open are dropped, never queued. Fixes the sim startup race where the driver tried mock_esp32 before it listened and stayed in dry mode (task 0014).
* A feedback line that is not valid UTF-8 is discarded like other invalid lines instead of raising.
