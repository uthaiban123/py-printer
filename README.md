# py-printer Print Job Manager

Small Tkinter application that lists Windows print spooler jobs and lets an operator cancel unwanted items without opening the system print queue dialog.

## Features
- Enumerates local and network printers available to the signed-in Windows user.
- Shows queued job id, document title, owner, and reported status.
- Cancels one or multiple selected jobs in a single action.
- Refreshes the queue list automatically after each cancellation.

## Requirements
- Windows 10 or later.
- Python 3.9 or newer (tested with CPython).
- pywin32 providing the win32print module.

Tkinter ships with the standard Python installer on Windows, so no extra install step is required for the UI toolkit.

## Quick start (from source)
1. Clone or download this repository.
2. (Optional) create a virtual environment with the command python -m venv .venv.
3. Activate it and install the dependency by running pip install pywin32.
4. Launch the app with python py-printer-managment.py.

The window will appear with a printer dropdown and the first discovered printer selected.

## Using the GUI
- Choose the printer whose queue you want to inspect.
- Press the Load Print Jobs button to pull the current queue.
- Select one or many entries in the list (Ctrl+Click or Shift+Click).
- Click Cancel Selected Jobs to remove them from the queue.
- Use the load button again to refresh as needed.

If the queue is empty the list remains blank. When a cancellation fails the app shows the Windows error message so you can correct permissions or restart the spooler service.

## Packaged executable
A frozen build created with PyInstaller is shipped at dist/py-printer-managment.exe. Double-click the executable on a Windows machine to launch it without Python installed.

## Building the executable yourself
1. Install PyInstaller in your environment (pip install pyinstaller).
2. Run the build command from the project root:
    pyinstaller --clean py-printer-managment.spec
3. The compiled binary appears under dist and build artifacts under build.

The provided spec file disables the console window and bundles the single GUI script.

## Project layout
    py-printer-managment.py     - Tkinter GUI logic and print job cancellation helpers
    py-printer-managment.spec   - PyInstaller build recipe
    build/                      - PyInstaller build intermediates (generated)
    dist/                       - Packaged executable output (generated)

## Troubleshooting
- Run the program as an account with permission to manage print jobs on the target printer.
- Ensure the Windows Print Spooler service is running.
- If printers do not appear, restart the app after reconnecting to the network or reinstall the printer driver.

## Contributing
Bug reports and improvements are welcome. Open an issue or submit a pull request with a clear description of the change and testing steps.

## License
No license file is included. Add one if you plan to distribute the binary publicly.
