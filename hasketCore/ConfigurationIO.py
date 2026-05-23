
class ConfigurationIO:

    @staticmethod
    def _parseConfigLine(inputLine: str) -> tuple[str, str] | None:
        position = 0
        state = "keyword"
        consKeyword = ""
        consOption = ""
        while position != len(inputLine):
            currentChar = inputLine[position]
            position += 1
            if currentChar == ":" and state == "keyword":
                position += 1
                state = "parameter"
                continue
            if state == "keyword":
                consKeyword += currentChar
            elif state == "parameter":
                consOption += currentChar
        return consKeyword, consOption

    @staticmethod
    def readConfigFile() -> dict | None:
        importData = []
        try:
            with open("HaskConf.cfg", "r") as configFile:
                mData = ""
                while len(mData) == 0:
                    mData = configFile.readline()
                print("HELP!")
                if mData[-1] == "\n":
                    mData = mData[:-1]

                while mData != "":
                    importData.append(ConfigurationIO._parseConfigLine(mData))
                    mData = configFile.readline()
                    if len(mData) == 0:
                        continue
                    if mData[-1] == "\n":
                        mData = mData[:-1]

            keywords = [key[0] for key in importData]
            parameters = [param[1] for param in importData]
            return dict(zip(keywords, parameters))
        except OSError:
            return None