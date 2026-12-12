queue = [("Annie", "Dancing Queen"), ("Allen", "Country Roads"), ("Bedir","Ulala")]

def show_queue(queue):
  """Print everyone currently in the queue"""

  if queue:
    print()
    print("Current queue:")
    print()
    for i, singer in enumerate(queue):
      name, song = singer
      print(f"{i + 1}. {name} - {song}")
    print()
    print("Options:  add / next / top / remove / quit")
  else:
    print()
    print("There is no one left in queue~:")
    print()
    print("Options:  add / quit")


def prompt_for_singer():
  """Ask for a name and a song, and return them cleaned up."""
  name = input("Name: ").strip().title()
  song = input("Song: ").strip().title()
  return name, song

def add_singer(queue):
  """Ask for the singer and add them to the queue"""

  name, song = prompt_for_singer()

  if name == "" or song == "":
    print("sorry, you cannot enter blank space.")
    return
  else: 
    queue.append((name, song))
    print()
    print(f"Added {name} to the queue.")

def next_singer(queue):

  name, song = queue.pop(0)
  print()
  print(f"NOW UP: {name} - {song}")

def move_to_top(queue):

  if len(queue) > 1:
    try:
      position = int(input("Who do you want to move to the top? Enter a number: "))
    except ValueError:
      print()
      print("you didnt write a number or you just got out from range of list.")
      return

    print()
    singer = queue.pop(position - 1)
    queue.insert(0, singer)
    name, song = singer
    print(f"Moved {name} to the top of the queue!")
  
  elif len(queue) <= 0: 
     print("sorry there is no enough people")

def remove_singer(queue): 
  """Remove singer fron the queue"""
  # This function runs normally even if the queue is empty and there's no one to remove. Write a guard clause that warns the user and stops the function if the queue is empty.
  name = input("Who do you want to remove? ").strip().title()
  print()
  for singer in queue:
    if singer[0] == name:
      queue.remove(singer)
      print(f"Removed {name} from the queue.")
      return 
  print(f"There's no one named {name} in the queue.")


def run_app(queue):
    print("=" * 44)
    print("Welcome to Sing Out: A Karaoke Queue Manager")
    print("=" * 44)

    is_running = True 

    while is_running: 
      show_queue(queue)
      command = input("> ")

      if len(queue) > 0:
        if command == "quit": 
          is_running = False
          print("The queue is closed. Good night!")
        elif command == "add": 
          add_singer(queue)
        elif command == "next":
          next_singer(queue)
        elif command == "top":
          move_to_top(queue)
        elif command == "remove":
          remove_singer(queue)
        else: 
          print(f"Sorry, I don't know the command '{command}'")
      else:
        if command == "quit": 
          is_running = False
        elif command == "add": 
          add_singer(queue)
        else: 
          print(f"Sorry, I don't know the command '{command}'")

run_app(queue)




