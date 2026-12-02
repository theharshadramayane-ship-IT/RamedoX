# RamedoX

**A Video Sharing Platform Prototype**

RamedoX is a video-sharing platform prototype focused on making video uploading, processing, and playback accessible and efficient.

The project explores the core workflow of a video platform, starting with video uploads and video processing using FFmpeg.

## Project Overview

The initial goal of RamedoX is to develop a working prototype that demonstrates:

- Video uploading through a web interface.
- Backend processing using Python and FastAPI.
- Video quality conversion using FFmpeg.
- Support for 360p and 720p video outputs.
- Video playback through a web-based player.

## Project Vision

To explore the development of an accessible video-sharing platform that can support creators and viewers, including users with limited internet connectivity.

## Current Development Stage

RamedoX is currently in its prototype development stage. Features are being developed and tested incrementally.

## Repository

This repository contains the source code and development documentation for the RamedoX prototype.


## Problem Statement

Video-sharing platforms allow users to upload and watch videos, but video playback can become difficult when users have slow or unstable internet connections.

Large video files may take more time to load and consume significant network bandwidth. This can result in buffering and a poor viewing experience.

RamedoX aims to address this problem by developing a video-sharing prototype that explores video uploading, video processing, and multiple video resolutions.

The project focuses on:
- Uploading video files through a web interface.
- Processing videos using FFmpeg.
- Exploring 360p and 720p video output.
- Providing a simple interface for video playback.
- Improving the viewing experience for users with limited internet bandwidth.

**Development note:** Features that are not yet implemented or tested will be documented as planned or in progress.

## Project Objectives

The main objectives of RamedoX are:

1. To develop a simple video-sharing platform prototype.
2. To allow users to upload video files.
3. To explore video processing using FFmpeg.
4. To generate different video resolutions, such as 360p and 720p.
5. To provide a simple video playback interface.
6. To explore ways to reduce bandwidth usage through lower-resolution video options.
7. To build practical experience with backend development and video processing.

## Target Audience

RamedoX is designed as a prototype for users who want a simple video-sharing and playback experience.

Potential target users include:

- **Students:** For exploring and sharing educational video content.
- **Content Creators:** For uploading and sharing video files.
- **Users with Slow Internet:** For exploring lower-resolution playback options.
- **Developers:** For learning about video uploading, backend APIs, and video processing.

The current project is a prototype and may be extended to support a wider audience in the future.

## Key Features

The RamedoX prototype focuses on the following features:

- **Video Upload:** Upload video files through the application.
- **Video Processing:** Process uploaded videos using FFmpeg.
- **Multiple Resolutions:** Explore 360p and 720p video conversion.
- **Video Playback:** Provide a browser-based video playback interface.
- **Video Management:** Maintain information about uploaded videos.
- **Simple User Interface:** Provide a straightforward interface for uploading and watching videos.

**Note:** Some features may still be under development. Their implementation and testing status will be updated as the project progresses.


## Technology Stack

RamedoX uses the following technologies for its prototype:

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Building backend APIs |
| FFmpeg | Video processing and conversion |
| HTML | Structuring web pages |
| CSS | Styling the user interface |
| JavaScript | Frontend interactions |
| HTML5 Video | Browser-based video playback |
| Git and GitHub | Version control and project hosting |

The technology stack may be extended as new requirements are implemented.


## System Architecture

RamedoX follows a frontend and backend architecture.

### 1. Frontend Layer
- Provides the video upload interface.
- Displays available video information.
- Provides the video playback page.
- Communicates with the backend APIs.

### 2. Backend Layer
- Uses Python and FastAPI.
- Handles video upload requests.
- Manages video-related information.
- Coordinates video processing tasks.

### 3. Video Processing Layer
- Uses FFmpeg for video conversion.
- Explores generating 360p and 720p versions.
- Stores processed video files for playback.

### 4. Playback Layer
- Uses the browser's HTML5 video player.
- Allows users to watch available video files.

### Basic Workflow

1. User selects and uploads a video.
2. Frontend sends the video to the backend.
3. Backend handles the upload.
4. FFmpeg processes the video into different resolutions.
5. Processed videos are made available for playback.
6. User selects and watches a video.

**Development note:** This describes the intended prototype architecture. Actual implementation status may vary by component.

## Project Folder Structure

The RamedoX project is organized into separate frontend and backend directories.

```text
ramedox-prototype/
│
├── backend/
│   ├── main.py
│   ├── transcode.py
│   └── uploads/
│
├── frontend/
│   ├── index.html
│   └── player.html
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Directory Description

- `backend/`: Contains backend application logic.
- `main.py`: Contains FastAPI application and API endpoints.
- `transcode.py`: Handles video conversion using FFmpeg.
- `uploads/`: Stores uploaded or processed video files.
- `frontend/`: Contains the user interface.
- `index.html`: Provides the video upload and listing interface.
- `player.html`: Provides the video playback interface.
- `requirements.txt`: Lists Python dependencies.
- `README.md`: Contains project documentation.

**Note:** Update this structure if your actual repository has a different folder or file arrangement.


## Backend Overview

The backend of RamedoX is developed using Python and FastAPI.

It is responsible for handling communication between the frontend and the video processing system.

### Main Responsibilities

- Accept video upload requests.
- Handle uploaded video files.
- Manage video-related information.
- Coordinate video processing through FFmpeg.
- Provide video information through API endpoints.
- Make video files available for playback.

The backend is designed to keep application logic separate from the frontend interface.



## FastAPI Setup

FastAPI is used to build the backend API services of RamedoX.

### Why FastAPI?

- Simple and easy-to-use Python framework.
- Supports REST API development.
- Provides automatic API documentation.
- Supports asynchronous request handling.
- Integrates with Python libraries.

### Backend Setup

1. Install Python.
2. Open the project directory.
3. Navigate to the backend directory.
4. Install the required Python packages.
5. Start the FastAPI application.

FastAPI provides the foundation for handling video-related requests in RamedoX.

## Video Upload Workflow

Video uploading is one of the main functionalities planned for RamedoX.

### Upload Process

1. User opens the RamedoX frontend.
2. User selects a video file.
3. Frontend sends the selected file to the backend.
4. FastAPI receives the upload request.
5. Backend handles the uploaded video.
6. Video information can be made available to the application.

### Main Components

- Frontend upload interface.
- FastAPI upload endpoint.
- File handling logic.
- Video storage directory.

The upload workflow provides the starting point for video processing and playback.


## Video Storage

RamedoX uses a local directory approach for storing video files in its prototype.

### Storage Responsibilities

- Store uploaded video files.
- Maintain processed video files.
- Organize video files for application access.
- Make stored videos available for playback.

### Storage Directory

The backend includes an `uploads/` directory for video file storage.

### Future Improvements

- Cloud-based video storage.
- Better file organization.
- Storage usage management.
- File cleanup and deletion functionality.
- Secure access to stored videos.

Cloud storage and advanced storage management are future improvements unless implemented separately.


## FFmpeg Integration

FFmpeg is used for video processing and conversion in RamedoX.

FFmpeg is a multimedia framework that supports video and audio processing.

### Purpose of FFmpeg

- Convert video files into different formats.
- Change video resolution.
- Process video and audio streams.
- Generate different quality versions of videos.

### RamedoX Integration

The backend uses Python subprocess functionality to execute FFmpeg commands.

The `transcode.py` file is responsible for coordinating video conversion tasks.

FFmpeg integration helps explore multiple video quality options for users with different internet speeds.


## 360p Video Transcoding

RamedoX explores 360p video transcoding to provide a lower-resolution video option.

### Benefits of 360p

- Requires less bandwidth than higher-resolution video in comparable encoding conditions.
- Can reduce video data usage.
- Can be useful for users with slower internet connections.
- Provides an alternative to higher-resolution playback.

### Processing

The backend uses FFmpeg to explore conversion of uploaded videos into 360p output.

The generated video can be used by the playback interface when the feature is implemented and tested successfully.


## 720p Video Transcoding

RamedoX also explores 720p video transcoding for users who prefer higher video quality.

### Benefits of 720p

- Provides higher visual detail than 360p.
- Offers an alternative for users with suitable internet connectivity.
- Supports better viewing quality on larger displays.

### Processing

FFmpeg is used to process videos and generate a 720p version.

The 720p output is intended to provide a higher-quality playback option alongside 360p.


## Video Playback

Video playback is an important part of the RamedoX user experience.

The project explores browser-based video playback using the HTML5 video element.

### Playback Responsibilities

- Display available video files.
- Load the selected video.
- Provide standard playback controls.
- Allow users to play and pause videos.
- Support available video quality options when implemented.

### Future Scope

Adaptive video streaming can be explored to improve playback under changing network conditions.

HLS.js may be considered for HLS playback if HLS streaming is implemented.


## Frontend Overview

The RamedoX frontend provides the user interface for interacting with the video-sharing application.

It is built using HTML, CSS, and JavaScript.

### Main Responsibilities

- Provide a video upload interface.
- Communicate with backend APIs.
- Display video-related information.
- Provide a video playback page.
- Create a simple and user-friendly experience.

### Frontend Components

- `index.html`: Main application interface.
- `player.html`: Video playback interface.

The frontend communicates with the backend to perform video-related operations.


## API Endpoints

RamedoX uses FastAPI to provide backend API functionality.

The main API operations are:

| Operation | Purpose |
|---|---|
| Video Upload | Accept uploaded video files |
| Video Listing | Retrieve available video information |
| Video Details | Retrieve information about a selected video |

### API Responsibilities

- Receive frontend requests.
- Validate and handle incoming data.
- Process video-related operations.
- Return appropriate responses.

**Note:** Refer to `backend/main.py` for the exact HTTP methods and endpoint URLs. Only endpoints implemented in the source code should be considered available.



## Installation Instructions

Follow these steps to set up the RamedoX project locally.

### Prerequisites

- Python installed on your system.
- Git installed on your system.
- FFmpeg installed and accessible through the system PATH.
- A code editor such as Visual Studio Code.

### Clone the Repository

```bash
git clone https://github.com/theharshadramayane-ship-IT/RamedoX.git
```

### Navigate to the Project

```bash
cd RamedoX
```

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

Make sure the required dependencies and FFmpeg are installed before running the application.



## Running the Project

After installing the required dependencies, the backend application can be started locally.

### Step 1: Open the Backend Directory

```bash
cd backend
```

### Step 2: Start the FastAPI Server

If the FastAPI application instance is named `app` inside `main.py`, use:

```bash
uvicorn main:app --reload
```

### Step 3: Open API Documentation

Visit the following address in your browser:

```text
http://127.0.0.1:8000/docs
```

### Step 4: Open the Frontend

Open the frontend HTML files in a browser or use a local development server.

**Note:** These instructions assume the project has the required dependencies, files, and configuration in place.



## Testing Documentation

Testing is important to verify the functionality and reliability of RamedoX.

### Areas to Test

1. Backend server startup.
2. API endpoint responses.
3. Video file upload.
4. Uploaded file storage.
5. FFmpeg video conversion.
6. 360p video output.
7. 720p video output.
8. Browser-based video playback.

### Testing Goals

- Identify errors during video uploading.
- Verify video processing results.
- Check whether generated files can be played.
- Improve application reliability.

Testing results should be documented as features are implemented and verified.


## Future Improvements

RamedoX can be extended with additional features to improve performance, usability, and scalability.

### Planned Enhancements

- Adaptive bitrate streaming.
- HLS-based video streaming.
- Cloud video storage.
- User registration and authentication.
- Video search functionality.
- Video categories and playlists.
- Video thumbnails.
- Improved video management.
- Database integration.
- Video analytics.
- Responsive user interface.
- Better error handling and security.

These improvements represent the possible future direction of the project and are not necessarily available in the current prototype.


## Contribution Guidelines

Contributions and suggestions are welcome to improve RamedoX.

### How to Contribute

1. Fork the repository.
2. Clone your fork.
3. Create a new feature branch.
4. Make your changes.
5. Test your changes.
6. Commit your changes with a meaningful message.
7. Push your branch.
8. Open a Pull Request.

### Contribution Best Practices

- Write clean and understandable code.
- Follow the existing project structure.
- Test changes before submitting them.
- Avoid committing unnecessary files.
- Explain the purpose of each change.

All contributions should help improve the functionality, performance, or documentation of RamedoX.


## License and Project Status

### Project Status

RamedoX is a video-sharing platform prototype focused on video uploading, video processing, and playback.

The project is under development. Some features may be incomplete or planned for future implementation.

### License

A license has not yet been specified for this repository.

A suitable open-source license can be selected and added to the repository in a separate `LICENSE` file.

### Project Goal

The long-term goal of RamedoX is to explore a simple and efficient video-sharing experience with multiple video quality options.