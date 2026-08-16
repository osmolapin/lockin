# LockIn

Feel like you're spending more time staring out the window than at your screen? LockIn watches you through your webcam, and when your focus drifts too long, it interrupts you with a full-screen motivational video until you're back on task.

## How it works

LockIn uses Google's MediaPipe Face Landmarker to track eye position from your webcam in real time. When your gaze drifts away from the screen for longer than a configurable threshold, it launches a random video from a folder you control, full-screen, until the video ends.

## Demo

to be added

## Prerequisites

- Python 3.10+
- [VLC](https://www.videolan.org/vlc/) 3.0.0+ installed and on your system PATH
- A webcam
- The MediaPipe Face Landmarker model file — download `face_landmarker.task` from [Google's model page](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) and place it at `model/face_landmarker.task` in the project root

## Installation

```bash
git clone https://github.com/osmolapin/lockin.git
cd lockin
pip install .
```

Dependencies are also listed in [pyproject.toml](pyproject.toml).

## Usage

1. Create a `videos/` folder in the project root and add one or more `.mp4` files — these are what plays when you lose focus. LockIn picks one at random each time.
2. Run:
   ```bash
   python src/main.py
   ```
In debug mode a window shows your face landmarks. Press `q` to quit.

## Configuration

Settings live in [config.yml](config.yml):

| Key | Description                                                                              |
|---|------------------------------------------------------------------------------------------|
| `focus_threshold` | How far your gaze can drift (0–1) before you're considered unfocused. Lower == stricter. |
| `max_unfocus_time_seconds` | How many seconds of continuous unfocus before a video plays.                             |
| `debug` | Shows the live face-landmark overlay and blendshape plot when `true`.                    |

## Known limitations

- Video playback embedding currently only works on macOS. Windows/Linux support would need `set_hwnd`/`set_xwindow` instead of `set_nsobject`.
- Focus detection currently uses horizontal eye position only — looking down or turning your head away (without moving your eyes) may not register as unfocused yet.

## License

Distributed under the [MIT license](LICENSE).

## Contact

Osmo Lapin