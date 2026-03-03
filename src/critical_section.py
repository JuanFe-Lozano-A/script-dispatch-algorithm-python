class CriticalSection:

    def __init__():
        pass

    def wait(status):
        status = status - 1
        if status < 0:
            return True, status
        return False, status
    
def signal(status):
    status = status + 1
    if status <= 0:
        return True, status
    return False, status