class GetTransferDataHelper:
    
    @staticmethod
    def ReplaceEmptyStringsWithNulls(data):
        for key, value in data.items():
            if value == "":
                data[key] = None
        return data