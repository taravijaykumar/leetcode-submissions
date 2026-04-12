class Logger:

    def __init__(self):
        self.key_to_timestammp = {}
        

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.key_to_timestammp:
            self.key_to_timestammp[message] = (timestamp + 10)
            return True
        
        if timestamp < self.key_to_timestammp[message]:
            return False
        
        self.key_to_timestammp[message] = timestamp + 10
        return True



# Your Logger object will be instantiated and called as such:
# obj = Logger()
# param_1 = obj.shouldPrintMessage(timestamp,message)