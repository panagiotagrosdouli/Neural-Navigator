# Native Gazebo + RViz2 commissioning

Existing guarded command resolver generates a grid route; a native differential-drive robot follows the route with odometry feedback. Known grid, no learned visual grounding or Nav2 claim.

ROS 2 Jazzy, Gazebo Harmonic, differential-drive SDF, bridge, measured pose/odometry and RViz markers/path, actual X11 screen recording, ROS bag. Run `xvfb-run -a -s '-screen 0 1600x900x24' bash gazebo/run.sh` in a sourced Jazzy environment with ros-gz, RViz2, rosbag2, Xvfb, openbox, wmctrl and ffmpeg. Results are published only after both windows, decoded video and live telemetry are verified. Mission outcome is reported separately from successful capture. [CI](https://github.com/panagiotagrosdouli/Neural-Navigator/actions/workflows/native-demo.yml). Not physical robot validation.
