from pathlib import Path
import common

def insertResourcepacks(optionspath:Path, targetpacks:list[common.VersionedDownloadableData]):
    raw = ""
    with open(optionspath, "r", encoding=common.FILE_ENCODING) as f:
        raw = f.read()
    starti = raw.find("resourcePacks")
    if starti == -1:
        return
    endi = raw.find("\n", starti)
    newdata = "resourcePacks:[\"vanilla\",\"mod_resources\""
    for pack in targetpacks:
        newdata = newdata + f",\"file/{pack["id"]}\""
    new = raw[:starti] + newdata + "]" + raw[endi:]
    with open(optionspath, "w", encoding=common.FILE_ENCODING) as f:
        f.write(new)