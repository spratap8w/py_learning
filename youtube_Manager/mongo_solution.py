from  pymongo import MongoClient
import bson
client = MongoClient("mongodb+srv://youtubepy:Mongo123@cluster0.n99c3lz.mongodb.net/", tlsAllowInvalidCertificates=True)
db = client["ytManager"]
video_collection = db["videos"]

print(video_collection)


def list_all_videos():
    videos = video_collection.find()
    for video in videos:
        print(f"Id: {video['_id']}, Video: {video['name']}, Duration: {video['time']}")

def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})

def update_video(upd_id, upd_name, upd_time):
    video_collection.update_one(
        {"_id": upd_id}, 
        {"$set": {"name": upd_name, "time": upd_time}}
        )
    

def  delete_video(del_id):
    video_collection.delete_one({"_id": del_id})


def main(): 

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
                list_all_videos()
                print("Listing all youtube videos...")
            case "2":
                print("Adding a new youtube video...")
                name = input("Enter video name : ")
                time = input("Enter video duration: ")
                add_video(name, time)      
            case "3":            
                print("Updating a youtube video details...")
                upd_id = bson.ObjectId(input("Enter to be updated video id: \n "))
                upd_name = input("Enter to be updated video name: \n ")
                upd_time = input("Enter to be updated video time: \n ")
                update_video(upd_id, upd_name, upd_time)
            case "4":            
                #print("Deleting a youtube video...")
                del_id = bson.ObjectId(input("Enter to be deleted video id: \n "))
                delete_video(del_id)

            case "5":            
                print("Exiting the program...")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
