Installations:

pip3 install yt-dlp
Or
pip install yt-dlp
Or 
pip install tkinter pillow yt-dlp requests


Installing in a virtual environment 

python -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
pip install yt-dlp pillow requests


Verifying the Installation

import yt_dlp
print("yt-dlp version:", yt_dlp.version.__version__)


FFmpeg Installation

For Windows:

1 Install Chocolatey (if not already installed):
@"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -InputFormat None -ExecutionPolicy Bypass -Command "iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))" && SET "PATH=%PATH%;%ALLUSERSPROFILE%\chocolatey\bin"

2 Install FFmpeg:
# choco install ffmpeg

For Linux (Debian/Ubuntu):

# Update package list
sudo apt update

# Install FFmpeg
sudo apt install ffmpeg

For Linux (Fedora/RHEL/CentOS):

# Fedora
sudo dnf install ffmpeg

# RHEL/CentOS 8+
sudo dnf install https://download1.rpmfusion.org/free/el/rpmfusion-free-release-8.noarch.rpm
sudo dnf install ffmpeg

# RHEL/CentOS 7
sudo yum install https://download1.rpmfusion.org/free/el/rpmfusion-free-release-7.noarch.rpm
sudo yum install ffmpeg

Verify Installation:

ffmpeg -version
	
