# Use the official Python 3.6 image from Docker Hub
FROM python:3.6

# Set the working directory in the container
WORKDIR /app


# Copy the requirements file into the container
COPY backend/requirements.txt .

# Install any dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the current directory contents into the container
COPY . .

# Define the command to run the application
CMD ["python", "backend/run.py"]
