Set WshShell = CreateObject("WScript.Shell")
strPath = Wscript.ScriptFullName
Set objFSO = CreateObject("Scripting.FileSystemObject")
Set objFile = objFSO.GetFile(strPath)
strFolder = objFSO.GetParentFolderName(objFile)

' Set the working directory to the folder containing the script
WshShell.CurrentDirectory = strFolder

' Run pythonw.exe (windowless python) on main.py. 0 hides the window.
WshShell.Run "pythonw.exe main.py", 0, False
