import json

def load_data():
    print("load_data function called")
    try:
        with open("youtube_videos.txt", "r") as file:
            test = json.load(file) 
            return test
    except FileNotFoundError:
        return []
    
    
def save_data_helper(videos):
    with open("youtube_videos.txt", "w") as file:    
        json.dump(videos, file)



def list_all_videos(videos):
    #print("list_all_videos function called ")
    print(f"\n ")
    print("*" * 70)
    for index, video in enumerate(videos, start=1)  :
        print(f"{index}. Name: {video['name']}, Duration: {video['time']}")

    



    print(f"\n ")
    print("*" * 70)
       


def add_video(videos):
    name = input("Enter video name : ")
    time = input("Enter video duration: ")
    videos.append({"name": name, "time": time})
    save_data_helper(videos)


def update_video(videos):
    upd_index = int(input("Enter to be updated video index: \n "))
    upd_name = input("Enter to be updated video name: \n ")
    upd_time = input("Enter to be updated video time: \n ")
    videos[(upd_index)-1] = {"name": upd_name, "time": upd_time}
    save_data_helper(videos)
    

def delete_video(videos):
    del_index = input("Enter to be deleted video index: \n ")
    del videos [int(del_index)-1]
    save_data_helper(videos)


def main():
    videos = load_data()

    while True:    
        print("\n Youtube Manager | choose an option:  ")
        print("1. list all youtube videos")
        print("2. add a new youtube video")
        print("3. update a youtube video details")
        print("4. delete a youtube video")
        print("5. Exit")
        choice = input("Enter your choice: \n ")
        


        match choice:
            case "1":       
                list_all_videos(videos)
                print("Listing all youtube videos...")
            case "2":
                print("Adding a new youtube video...")
                add_video(videos)      
            case "3":            
                print("Updating a youtube video details...")
                update_video(videos)
            case "4":            
                #print("Deleting a youtube video...")
                delete_video(videos)

            case "5":            
                print("Exiting the program...")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()


