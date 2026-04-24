import requests
print('@sorycoder | @soryxtool')
while True:
    sory = input('\x1b[1;92mmessage: \x1b[0m')
    print("\x1b[1;93m—"*60)
    
    try:
        sorycoder = "https://text.pollinations.ai/"
        
        soryxtool = requests.get(f"{sorycoder}{sory}")
        
        if soryxtool.status_code == 200:
            print(soryxtool.text)
        else:
            print(f"\x1b[1;91merror {soryxtool.status_code}")
            
    except Exception as e:
        print(f"\x1b[1;91mapi dead {e}")
        
    print("\x1b[1;94m—"*60)
                                     
