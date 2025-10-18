# Profile API with Cat Facts

A Django RESTful API endpoint that returns profile information along with dynamic cat facts from an external API.

## Features

- GET `/me` endpoint returning JSON response
- Dynamic cat facts from Cat Facts API
- Proper error handling and timeouts
- UTC timestamp in ISO 8601 format
- CORS headers configured
- Comprehensive logging

## Setup Instructions

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd profile_api