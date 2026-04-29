import sqlite3
conn = sqlite3.connect('youtube_videos.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS videos (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        time time not null
    )
''')
conn.commit()




def load_data():
    videos = []
    print("load_data function called")
    try:
        cursor.execute("SELECT *  FROM videos lilit 10 ")
        for row in cursor.fetchall():  
            print(row)
            return  videos 
    except sqlite3.Error as e:
        print(f"Error loading data: {e}")
        return []
    
    
def save_data_helper(videos):
    pass
    



def list_all_videos():
    #print("list_all_videos function called ")
    print(f"\n ")
    print("*" * 70)
    cursor.execute("SELECT *  FROM videos limit 10 ")
    for row in cursor.fetchall():
        print(f"{row[0]}. Name: {row[1]}, Duration: {row[2]}")
    print(f"\n ")
    print("*" * 70)
       

def add_video(name, time):
    cursor.execute("INSERT INTO videos (name, time) VALUES (?, ?)", (name, time))   
    conn.commit()


def update_video(upd_id, upd_name, upd_time):
    cursor.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?", (upd_name, upd_time, upd_id))
    conn.commit()
    

def delete_video(del_id):    
    cursor.execute("delete from  videos where id = ?", (del_id,))
    conn.commit()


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
                upd_id = int(input("Enter to be updated video id: \n "))
                upd_name = input("Enter to be updated video name: \n ")
                upd_time = input("Enter to be updated video time: \n ")
                update_video(upd_id, upd_name, upd_time)
            case "4":            
                #print("Deleting a youtube video...")
                del_id = int(input("Enter to be deleted video id: \n "))
                delete_video(del_id)

            case "5":            
                print("Exiting the program...")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
