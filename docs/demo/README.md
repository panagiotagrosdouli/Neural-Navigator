# Recorded ROS 2 algorithm demo

Actual request/reply messages from the existing ROS 2 Jazzy nodes, using synthetic inputs. Frames visualize accepted planned routes progressively (not executed robot motion) and rejected commands; this is not Gazebo, RViz screen capture, or physical robot footage. The MP4 is decoded in CI before publication.

- [MP4](demo.mp4) · [Telemetry](telemetry.json) · [SHA-256](SHA256SUMS) · [Provenance](provenance.txt)
- [CI artifacts](https://github.com/panagiotagrosdouli/Neural-Navigator/actions/workflows/ros-video.yml)

Reproduce in a sourced Jazzy environment from repository root: `python3 tools/ros_video.py`; then install matplotlib and FFmpeg and run `python tools/render_video.py`. The workflow runs both stages and publishes the generated media only after validation.
