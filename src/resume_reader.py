def read_resume():

    try:

        file = open("data/resume.txt", "r")

        resume = file.read()

        file.close()

        return resume

    except FileNotFoundError:

        print("Error:resume.txt file not found!" )

        return ""