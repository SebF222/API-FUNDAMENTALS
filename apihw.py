import requests
import json

favorite_activities = []

def get_random_activity():
    try:
        response = requests.get("https://bored-api.appbrewery.com/random")
        response.raise_for_status()
        data = response.json()
        
        print("\nRandom Activity Suggestion:")
        print(f"Activity: {data['activity']}")
        print(f"Type: {data['type']}")
        print(f"Participants: {data['participants']}")
        print("Ready to try it?")
        
        save_option = input("\nWould you like to save this activity? (y/n): ").lower()
        if save_option == 'y':
            favorite_activities.append(data)
            print("Activity saved!")
            
    except requests.RequestException as e:
        print(f"Error fetching activity: {e}")
    except KeyError:
        print("Error: Invalid response format")

def get_activity_by_type():
    types = ["education", "recreational", "social", "diy", "charity", "cooking", "relaxation", "music", "busywork"]
    
    print("\nAvailable activity types:")
    for i, activity_type in enumerate(types, 1):
        print(f"{i}. {activity_type.title()}")
    
    try:
        choice = int(input("\nChoose a type (1-9): ")) - 1
        if 0 <= choice < len(types):
            selected_type = types[choice]
            
            response = requests.get(f"https://bored-api.appbrewery.com/filter?type={selected_type}")
            response.raise_for_status()
            data = response.json()
            
            print(f"\n{selected_type.title()} Activity Suggestion:")
            print(f"Activity: {data[0]['activity']}")
            print(f"Type: {data[0]['type']}")
            print(f"Participants: {data[0]['participants']}")
            
            save_option = input("\nWould you like to save this activity? (y/n): ").lower()
            if save_option == 'y':
                favorite_activities.append(data[0])
                print("Activity saved!")
                
        else:
            print("Invalid choice! Please choose 1-9.")
            
    except ValueError:
        print("Invalid input! Please enter a number.")
    except requests.RequestException as e:
        print(f"Error fetching activity: {e}")
    except KeyError:
        print("Error: Invalid response format")

def get_activity_by_participants():
    try:
        participants = int(input("\nHow many participants? "))
        
        response = requests.get(f"https://bored-api.appbrewery.com/filter?participants={participants}")
        response.raise_for_status()
        data = response.json()
        
        print(f"\nActivity for {participants} participant(s):")
        print(f"Activity: {data[0]['activity']}")
        print(f"Type: {data[0]['type']}")
        print(f"Participants: {data[0]['participants']}")
        
        save_option = input("\nWould you like to save this activity? (y/n): ").lower()
        if save_option == 'y':
            favorite_activities.append(data[0])
            print("Activity saved!")
            
    except ValueError:
        print("Invalid input! Please enter a number.")
    except requests.RequestException as e:
        print(f"Error fetching activity: {e}")
    except KeyError:
        print("Error: Invalid response format")

def save_favorite_activity():
    if not favorite_activities:
        print("\nNo activities to save! Try getting some activities first.")
        return
    
    print(f"\nYou have {len(favorite_activities)} favorite activities saved in memory.")
    
    try:
        with open("favorite_activities.txt", "w") as f:
            for activity in favorite_activities:
                f.write(f"Activity: {activity['activity']}\n")
                f.write(f"Type: {activity['type'].title()}\n")
                f.write(f"Participants: {activity['participants']}\n")
                f.write("-" * 40 + "\n")
        print("All favorite activities saved to file!")
    except IOError:
        print("Error saving activities to file.")

def view_saved_activities():
    if favorite_activities:
        print(f"\nYour Saved Activities ({len(favorite_activities)} total):")
        print("=" * 30)
        for i, activity in enumerate(favorite_activities, 1):
            print(f"{i}. {activity['activity']}")
            print(f"   Type: {activity['type'].title()}")
            print(f"   Participants: {activity['participants']}")
            print()
    else:
        print("\nNo saved activities yet! Save some activities first.")
    
    try:
        with open("favorite_activities.txt", "r") as f:
            content = f.read()
            if content:
                print("\nActivities from file:")
                print("=" * 20)
                print(content)
    except FileNotFoundError:
        pass
    except IOError:
        print("Error reading activities file.")

def show_menu():
    print("\nBored Activity Finder")
    print("=" * 33)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. Save my favorite activities")
    print("5. View my saved activities")
    print("6. Exit")

def main():
    print("Welcome to the Bored Activity Finder!")
    
    while True:
        show_menu()
        
        try:
            choice = input("\nChoose an option (1-6): ")
            
            if choice == '1':
                get_random_activity()
            elif choice == '2':
                get_activity_by_type()
            elif choice == '3':
                get_activity_by_participants()
            elif choice == '4':
                save_favorite_activity()
            elif choice == '5':
                view_saved_activities()
            elif choice == '6':
                print("Thanks for using Bored Activity Finder!")
                break
            else:
                print("Invalid choice! Please choose 1-6.")
                
        except KeyboardInterrupt:
            print("\npeace out!")
            break

if __name__ == "__main__":
    main()