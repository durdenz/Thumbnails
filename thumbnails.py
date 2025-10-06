import os
from moviepy.editor import VideoFileClip

def process_files_in_directory(directory_path):
    """
    Opens and processes each file in the given directory.

    Args:
        directory_path (str): The path to the directory containing the files.
    """
    try:
        # List all entries (files and directories) in the specified path
        for entry_name in os.listdir(directory_path):
            if (entry_name.endswith('mp4')):
                full_path = os.path.join(directory_path, entry_name)

                # Check if the entry is a file (and not a subdirectory)
                if os.path.isfile(full_path):
                    try:
                        # Create a thumbnail for each file
                        video_file = entry_name
                        video_path = full_path
                        base_name, _ = os.path.splitext(full_path)
                        thumbnail_file = base_name + ".jpg"
                        create_video_thumbnail(video_file, thumbnail_file)
                    except UnicodeDecodeError:
                        print(f"Skipping file {entry_name}: Could not decode with UTF-8. Try a different encoding or binary mode ('rb').")
                    except Exception as e:
                        print(f"Error processing file {entry_name}: {e}")
    except FileNotFoundError:
        print(f"Error: Directory not found at '{directory_path}'")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")



def create_video_thumbnail(video_path, output_thumbnail_path, time_in_seconds=0):
    """
    Creates a thumbnail from a video file at a specified time.

    Args:
        video_path (str): The path to the input video file.
        output_thumbnail_path (str): The path to save the output thumbnail image.
        time_in_seconds (float): The time (in seconds) in the video to extract the frame from.
                                  Defaults to 0 (the first frame).
    """
    try:
        clip = VideoFileClip(video_path)
        clip.save_frame(output_thumbnail_path, t=time_in_seconds)
        clip.close()  # Close the clip to release resources
        print(f"Thumbnail created successfully at: {output_thumbnail_path}")
    except Exception as e:
        print(f"Error creating thumbnail: {e}")

#if __name__ == "__main__":
    # Example usage:
    # video_file = "input_video.mp4"  # Replace with your video file name
    # thumbnail_file = "thumbnail.jpg"
    
    # Create a thumbnail from the first frame
    # create_video_thumbnail(video_file, thumbnail_file)

    # Create a thumbnail from a specific time (e.g., 10 seconds into the video)
    # create_video_thumbnail(video_file, "thumbnail_at_10s.jpg", time_in_seconds=10)



# Example usage:
# Replace 'your_directory_path_here' with the actual path to your directory
target_directory = '.'
process_files_in_directory(target_directory)