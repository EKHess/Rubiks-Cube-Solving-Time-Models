import os

'''
The following function attempts to locate a file in a directory, where the filename contains a particular string. 

It takes in:
    - directory: the path to the directory to be searched
        - defaults to your pwd
    - string: the string we wish to find in the filenames in the directory

It returns:
    - filename: if "string" is in any of the filenames in "directory", this will be the string of the filename
    - none: if no filename contains "string", returns none
'''
def find_file(directory, string):
    try:
        # Get list of all files in the directory
        filenames = os.listdir(directory)

        # Filter out only files (exclude directories)
        filenames = [f for f in filenames if os.path.isfile(os.path.join(directory, f))]

        # Find the first file that contains "string" in its name
        for filename in filenames:
            if string in filename:
                return filename

        # If no such file is found
        return None

    except FileNotFoundError:
        print(f"Directory '{directory}' does not exist.")
        return None
