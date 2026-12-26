class BaseLogger:
    def log(self, msg):
        print(msg)
class ErrorLogger(BaseLogger):
    def log(self, msg):
        print(f"ERROR: {msg}")
msg = input()
el = ErrorLogger()
el.log(msg)