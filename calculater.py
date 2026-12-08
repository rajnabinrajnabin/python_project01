HISTERY_FILE = 'history.txt'


def show_history():
    f =  open(HISTERY_FILE , 'r') 
    lines = f.readlines()
    if(len(lines) ==0):
      print('History not found !!')
    else:
      for line in lines:
        print(line.strip())
    f.close()

def clear_history():
  with open(HISTERY_FILE , 'w') as f:
    f.write("");
  print("!! History Cleared !!")


def save_history(eqution , result):
  with open(HISTERY_FILE , 'a') as f:
    f.write(f"{eqution} = {result} \n")
    

def calculate(user_input):
  parts =  user_input.split()
  if(len(parts) != 3):
    print("Invalid input . Please enter valid input like : 1 + 1. Mantain space betwee num ")
    return
  num1 = float(parts[0])
  num2 = float(parts[2])
  op = parts[1]
  
  if(op =="+"):
    result = num1+num2
  elif(op=="-"):
    result = num1 - num2
  elif(op=="*"):
    result = num1 * num2
  elif(op=="/"):
    if(num2 ==0):
      print(f"Please Enter valid input. You enterd {num1} / {num2}")
      return
    result = num1 / num2
  
  
  if int(result) == result:
    result = int(result)
  save_history(user_input , result)
  print("Result : " , result)

def main():
   while True:
      user_input = input("__Enter a command like + - * /  or exit , clear , history : ")
      
      if(user_input == 'exit'):
       print("GoodBye !!")
       break
      elif(user_input =='clear'):
        clear_history()
   
      elif(user_input =='history'):
       show_history()
    
      else:
       calculate(user_input)
    
main()