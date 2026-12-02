# RamedoX

**A Video Sharing Platform Prototype**

RamedoX is a video-sharing platform prototype focused on video uploading, video processing, and browser-based playback. It explores how multiple video resolutions can help provide a better viewing experience for users with different internet connection speeds.

The current prototype uses **Python, FastAPI, and FFmpeg** to upload videos, generate 360p and 720p versions, and make them available for playback.

---

## 1. Project Overview

The initial development goal of RamedoX is to demonstrate the core workflow of a video-sharing platform:

- Upload a video through a web interface.
- Receive and handle the video using a FastAPI backend.
- Process the uploaded video using FFmpeg.
- Generate 360p and 720p video versions.
- Play processed videos through a browser-based video player.
- Switch between available video qualities.
- Test playback under simulated slow network conditions.

RamedoX is currently a working prototype of these core functionalities. It is not yet a complete production-ready video-sharing platform.

## 2. Problem Statement

Video-sharing platforms allow users to upload and watch videos, but playback can become difficult when users have slow or unstable internet connections.

Large video files can consume significant bandwidth and may take longer to load. This can lead to buffering and a poor viewing experience.

RamedoX explores a solution by processing uploaded videos into multiple resolutions, allowing viewers to choose between available quality options.

The prototype focuses on:

- Video uploading through a web interface.
- Backend video processing using FFmpeg.
- Generating 360p and 720p video versions.
- Browser-based video playback.
- Testing different video qualities under simulated network limitations.

## 3. Project Objectives

1. Develop a working video-sharing platform prototype.
2. Implement video uploading using FastAPI.
3. Integrate FFmpeg with the Python backend.
4. Generate multiple video resolutions, including 360p and 720p.
5. Provide browser-based video playback.
6. Implement and verify video quality switching.
7. Test playback under simulated Slow 3G network conditions.
8. Build practical experience with backend development and video processing.

## 4. Project Vision

The long-term vision of RamedoX is to explore an accessible and efficient video-sharing experience for creators and viewers, including users with limited internet connectivity.

The project will be developed incrementally, starting with a reliable core video workflow before introducing advanced infrastructure and platform features.

## 5. Target Audience

Potential target users include:

- **Students:** Sharing and watching educational video content.
- **Content Creators:** Uploading and sharing video content.
- **Users with Slow Internet:** Exploring lower-resolution playback options.
- **Developers:** Learning about backend APIs, video processing, and streaming workflows.

These are intended audiences; the current prototype does not yet implement complete user accounts or creator-viewer management.

## 6. Key Features and Implementation Status

| Feature | Description | Status |
|---|---|---|
| Video Upload | Upload video files through the application | Implemented and tested |
| Backend API | Handle video requests using FastAPI | Implemented and tested |
| FFmpeg Integration | Process uploaded videos | Implemented and tested |
| 360p Transcoding | Generate a lower-resolution video | Implemented and tested |
| 720p Transcoding | Generate a higher-resolution video | Implemented and tested |
| Video Playback | Play processed videos in a browser | Implemented and tested |
| Quality Switching | Switch between 360p and 720p | Tested successfully |
| Video Listing API | Retrieve uploaded video information | Implemented and tested |
| Video Details API | Retrieve information for an individual video | Implemented and tested |
| Slow 3G Testing | Test playback using browser network throttling | Tested successfully |
| Complete Frontend UI | Full video-sharing user interface | Not yet developed |
| Database Storage | Persistent video metadata storage | Planned |
| User Authentication | User registration and login | Planned |

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Backend API development |
| Uvicorn | Running the FastAPI application |
| FFmpeg | Video processing and transcoding |
| HTML | Web page structure |
| CSS | Basic frontend styling |
| JavaScript | Frontend interactions |
| HTML5 Video | Browser-based video playback |
| HTTP | Communication between frontend and backend |
| Git | Version control |
| GitHub | Source code hosting |

## 8. System Architecture

RamedoX follows a basic frontend, backend, and video-processing architecture.

### 8.1 Frontend Layer

The current frontend contains basic testing pages:

- `index.html`: Used to test video uploading.
- `player.html`: Used to test video playback and quality switching.

These pages are currently testing interfaces, not a complete production frontend.

### 8.2 Backend Layer

The backend is developed using Python and FastAPI.

Its responsibilities include:

- Receiving video upload requests.
- Saving uploaded video files.
- Calling the video transcoding functionality.
- Maintaining video metadata during application runtime.
- Providing video listing and video details APIs.
- Making video files accessible for playback.

### 8.3 Video Processing Layer

FFmpeg handles video conversion.

The Python backend invokes FFmpeg through subprocess functionality to generate the required video resolutions.

### 8.4 Playback Layer

The browser-based player uses HTML5 video playback to load and play the generated video files.

The prototype supports testing 360p and 720p versions.

## 9. Basic System Workflow

The current prototype follows this workflow:

1. A user selects a video through the upload testing page.
2. The frontend sends the video to the FastAPI backend.
3. The backend receives and saves the original video.
4. The backend invokes FFmpeg.
5. FFmpeg generates 360p and 720p versions.
6. The backend makes the generated video files available.
7. The video player loads the available video.
8. The viewer can switch between 360p and 720p.
9. Playback is tested under different network conditions.

## 10. Project Folder Structure

The current project structure is organized as follows:

```text
ramedox-prototype/
│
├── backend/
│   ├── main.py
│   ├── transcode.py
│   ├── requirements.txt
│   └── uploads/
│
├── Frontend/
│   ├── index.html
│   └── player.html
│
├── README.md
└── .gitignore
```

### Directory Description

| File / Directory | Purpose |
|---|---|
| `backend/` | Backend application |
| `backend/main.py` | FastAPI application and API endpoints |
| `backend/transcode.py` | FFmpeg video transcoding logic |
| `backend/requirements.txt` | Python dependencies |
| `backend/uploads/` | Local uploaded and processed video storage |
| `Frontend/` | Basic frontend testing pages |
| `Frontend/index.html` | Video upload testing page |
| `Frontend/player.html` | Video playback testing page |
| `README.md` | Project documentation |
| `.gitignore` | Files excluded from Git tracking |

## 11. Backend Implementation

The RamedoX backend uses Python and FastAPI.

### Main Responsibilities

- Handle incoming video uploads.
- Save original video files.
- Trigger video transcoding.
- Maintain video metadata in application memory.
- Return information about uploaded videos.
- Provide access to processed video files.

### Backend Files

**`main.py`**

Contains the FastAPI application, upload handling, video listing, video details, and upload directory access.

**`transcode.py`**

Contains the video conversion functionality that uses FFmpeg to generate different video resolutions.

**`requirements.txt`**

Contains the Python packages required by the backend.

## 12. FastAPI Configuration

FastAPI provides the API layer for the RamedoX prototype.

### Why FastAPI?

- Simple Python-based API development.
- Automatic API documentation.
- Support for asynchronous request handling.
- Integration with Python libraries.
- Suitable for building backend services.

### Dependencies

The current `backend/requirements.txt` includes:

```text
fastapi
uvicorn
python-multipart
```

## 13. Video Upload Functionality

Video uploading is one of the core implemented features.

### Upload Workflow

1. Open the upload testing page.
2. Select a video file.
3. Submit the upload request.
4. FastAPI receives the uploaded video.
5. The backend saves the original file.
6. The backend processes the video through FFmpeg.
7. The application returns the upload result and video information.

### Implementation Status

**Implemented and tested successfully.**

The upload API was tested, and successful upload responses were received with HTTP 200.

## 14. Video Storage

The current prototype uses local file storage.

### Storage Responsibilities

- Store original uploaded videos.
- Store generated 360p versions.
- Store generated 720p versions.
- Make video files available to the playback system.

### Current Limitation

Video metadata is maintained in application memory rather than a persistent database.

This means metadata may be lost when the backend application restarts. Persistent database storage is planned for a future development stage.

Cloud storage and advanced storage management are also future improvements.

## 15. FFmpeg Integration

FFmpeg is used for video processing and conversion.

### Main Responsibilities

- Read uploaded video files.
- Process video and audio streams.
- Change video resolution.
- Generate multiple video quality versions.
- Produce video files suitable for browser playback.

### Integration

The backend uses Python subprocess functionality to execute FFmpeg commands.

The `transcode.py` file coordinates the transcoding process.

**Implementation status:** FFmpeg integration has been successfully tested.

## 16. 360p Video Transcoding

The prototype generates a 360p video version from the uploaded original video.

### Purpose

- Provide a lower-resolution playback option.
- Explore reduced bandwidth usage.
- Support testing under slower network conditions.
- Give viewers an alternative to higher-resolution playback.

### Testing Status

- 360p output generated successfully.
- Output video resolution verified.
- Browser playback verified.
- Slow 3G playback tested successfully.

## 17. 720p Video Transcoding

The prototype also generates a 720p video version.

### Purpose

- Provide a higher-resolution playback option.
- Offer better visual detail than 360p.
- Support users with suitable network connectivity.

### Testing Status

- 720p output generated successfully.
- Output video resolution verified.
- Browser playback verified.
- Slow 3G playback tested successfully.

## 18. Video Playback

The prototype uses the browser's HTML5 video functionality.

### Playback Capabilities Tested

- Loading generated video files.
- Playing and pausing videos.
- Playing the 360p version.
- Playing the 720p version.
- Switching between available quality options.
- Loading video content using HTTP range requests.

The browser successfully returned HTTP 206 Partial Content during video playback testing.

### Future Scope

Adaptive bitrate streaming and HLS-based playback can be explored in future development stages.

These capabilities are not part of the currently verified implementation.

## 19. Video Quality Switching

Quality switching was tested through the basic video player page.

### Available Quality Options

- 360p
- 720p

### Testing Results

- 360p playback verified.
- 720p playback verified.
- Switching between the two quality options verified.
- Both video versions played successfully.

The current implementation provides quality selection between generated versions. It should not be confused with fully automatic adaptive bitrate streaming.

## 20. API Endpoints

The current FastAPI backend provides the following main API endpoints:

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| POST | `/upload` | Upload and process a video |
| GET | `/videos` | Retrieve the uploaded video list |
| GET | `/videos/{video_id}` | Retrieve details of a particular video |

### API Responsibilities

- Receive video upload requests.
- Handle video files.
- Return upload results.
- Retrieve video listing information.
- Retrieve individual video details.

### API Documentation

FastAPI automatically provides interactive API documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

## 21. Installation Instructions

### Prerequisites

Install the following tools:

- Python
- Git
- FFmpeg
- Visual Studio Code or another code editor

Make sure FFmpeg is accessible through the system PATH.

### Step 1: Clone the Repository

```bash
git clone https://github.com/theharshadramayane-ship-IT/RamedoX.git
```

### Step 2: Navigate to the Project

```bash
cd RamedoX
```

### Step 3: Navigate to the Backend

```bash
cd backend
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Verify FFmpeg

```bash
ffmpeg -version
```

If FFmpeg is installed correctly, its version and configuration information will be displayed.

## 22. Running the Project

The backend and frontend testing server run separately.

### Terminal 1: Start the Backend

Open PowerShell and run:

```powershell
cd C:\Users\PC\Desktop\ramedox-prototype\backend
```

Start FastAPI:

```powershell
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend address:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### Terminal 2: Start the Frontend Testing Server

Open another PowerShell window:

```powershell
cd C:\Users\PC\Desktop\ramedox-prototype
```

Start the local frontend server:

```powershell
python -m http.server 3000 --directory Frontend
```

Open the upload testing page:

```text
http://localhost:3000/index.html
```

The frontend testing server runs on port 3000, while the FastAPI backend runs on port 8000.

## 23. Testing and Verification

Testing was performed to verify the main prototype workflow.

### Functional Testing Checklist

| Test Case | Expected Result | Actual Status |
|---|---|---|
| Backend startup | FastAPI starts successfully | Passed |
| API documentation | Swagger UI opens | Passed |
| Video upload | Video is uploaded successfully | Passed |
| Original file storage | Original video is saved | Passed |
| FFmpeg integration | FFmpeg processes the video | Passed |
| 360p transcoding | 360p output is generated | Passed |
| 720p transcoding | 720p output is generated | Passed |
| Video playback | Generated video plays in browser | Passed |
| Quality switching | 360p and 720p can be selected | Passed |
| Video listing | Uploaded videos are returned | Passed |
| Video details | Individual video details are returned | Passed |
| HTTP range request | Partial content response is received | Passed |

### Slow 3G Network Testing

Chrome Developer Tools were used to simulate a Slow 3G network connection.

| Test | Result |
|---|---|
| Slow 3G network throttling | Configured |
| 360p playback | Passed |
| 720p playback | Passed |

Both quality options played successfully during the local browser throttling tests.

**Testing limitation:** Browser throttling is a simulated network test. It does not establish performance under every real-world mobile network condition.

## 24. Current Development Status

As of December 2, 2026, the core video-processing prototype has been implemented and tested.

### Completed

- [x] Project setup.
- [x] FastAPI backend setup.
- [x] Video upload API.
- [x] Original video storage.
- [x] FFmpeg integration.
- [x] 360p video transcoding.
- [x] 720p video transcoding.
- [x] Browser-based video playback.
- [x] 360p and 720p quality switching.
- [x] Video listing API.
- [x] Individual video details API.
- [x] HTTP 206 Partial Content verification.
- [x] Slow 3G testing for both resolutions.

### Not Yet Implemented

- [ ] Complete frontend user interface.
- [ ] User registration and authentication.
- [ ] Persistent database integration.
- [ ] Creator and viewer account management.
- [ ] Video search and categories.
- [ ] Video thumbnails.
- [ ] Cloud video storage.
- [ ] Adaptive bitrate streaming.
- [ ] HLS-based streaming.
- [ ] Background transcoding job management.
- [ ] Production deployment.
- [ ] Production-level performance and scalability testing.

## 25. Future Improvements

RamedoX can be extended with additional features as development progresses.

### Frontend Improvements

- Complete responsive user interface.
- Improved upload experience.
- Video listing and viewing pages.
- Better playback controls.

### Backend Improvements

- Persistent database integration.
- User authentication and authorization.
- Improved video metadata management.
- Better error handling and validation.
- Secure file handling.

### Video Infrastructure Improvements

- Adaptive bitrate streaming.
- HLS-based video delivery.
- Cloud-based video storage.
- Background transcoding workers.
- Video processing queues.
- Storage management and cleanup.

### Scalability Improvements

Advanced technologies such as message queues, distributed storage, and scalable video-processing infrastructure may be evaluated when the core application requirements justify them.

## 26. Contribution Guidelines

Contributions and suggestions are welcome.

### How to Contribute

1. Fork the repository.
2. Clone your fork.
3. Create a feature branch.
4. Make your changes.
5. Test the changes.
6. Commit with a meaningful message.
7. Push your branch.
8. Open a Pull Request.

### Contribution Best Practices

- Keep code readable and maintainable.
- Follow the existing project structure.
- Test changes before submitting them.
- Avoid committing generated video files or unnecessary dependencies.
- Document important implementation changes.

## 27. License

A license has not yet been specified for this repository.

A suitable open-source license can be selected and added in a separate `LICENSE` file.

## 28. Project Goal

The immediate goal of RamedoX is to establish a reliable video upload, processing, and playback workflow.

The prototype demonstrates the generation and playback of multiple video resolutions and provides a foundation for future development of a more complete video-sharing platform.

---

**RamedoX — Building the foundation for accessible video sharing.**