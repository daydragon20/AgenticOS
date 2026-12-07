' sync_stil.vbs
'
' Start sync.ps1 zonder dat er een consolevenster opflitst.
'
' Waarom dit bestand bestaat: de taak "AgenticOS GitHub Sync" draaide
' powershell.exe met -WindowStyle Hidden. Dat verbergt het venster PAS nadat
' Windows de console al heeft aangemaakt, dus flitste er elk half uur een
' zwart venster over het scherm. wscript.exe heeft zelf geen console en start
' PowerShell hieronder met vensterstijl 0 = verborgen vanaf het begin.
'
' sync.ps1 zet zelf zijn werkmap (Set-Location AgenticOS), dus hier hoeft
' niets ingesteld te worden.

Dim sh, cmd
Set sh = CreateObject("WScript.Shell")

cmd = "powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass " & _
      "-File ""C:\Users\natha\AgenticOS\sync.ps1"""

' 0 = verborgen venster, False = niet wachten op afloop
sh.Run cmd, 0, False
