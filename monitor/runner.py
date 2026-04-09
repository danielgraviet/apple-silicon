import collector

def main():
    process = collector.start()
    
    for plist_bytes in collector.stream(process):
        print("got a chunk: ", len(plist_bytes))
        
if __name__=="__main__":
    main()