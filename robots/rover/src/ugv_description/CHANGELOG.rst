^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package ugv_description
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

0.2.0 (2026-11-08)
------------------
* In sim, gz-sim's ``OdometryPublisher`` publishes the rover's true pose (world frame, ``base_link``, 50 Hz) on ``/ground_truth/odom``, for comparing odometry with ground truth. Its transform stays in Gazebo, so ``odom -> base_link`` remains ``ugv_driver``'s (task 0050).

0.1.1 (2026-11-02)
------------------
* Link masses now sum to the kit's 2755.5 g and the wheels are 42.5 mm wide, per the Waveshare product page; each mass is sourced or marked as an estimate, and the chassis takes the remainder (task 0009).
