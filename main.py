from PIL import Image
import math
import wx

def makeArt(path, savePath):

    characters = " @B%-_+~i!lI;:,"
    img_original = Image.open(path)
    img = img_original.convert("L")
    if img.height < img.width:
        img = img.resize(((img.height // 10), (img.width // 50)))
    elif img.height > img.width:
        img = img.resize(((img.height // 30), (img.width // 10)))
    else:
        img = img.resize((100, 50))

    ascii_Art = ""

    for i in range(img.height):
        for j in range(img.width):
            pixel = img.getpixel((j, i))
            index = math.floor(pixel * (len(characters) - 1) / 255)
            ascii_Art += characters[index]
        ascii_Art += "\n"

    with open(savePath, "w") as f:
        f.write(ascii_Art)
    return True

class HelloFrame(wx.Frame):
    def __init__(self, *args, **kw):
        super(HelloFrame, self).__init__(*args, **kw)
        self.SetBackgroundColour(wx.Colour(255,255,255))
    
        
        self.CreateStatusBar()
        self.SetStatusText("Ready!")

        makeArtButton = wx.Button(self, 1, "Convert image to ascii")
        quitButton = wx.Button(self, 2, "Quit", wx.Point(0,50))
        box = wx.BoxSizer(wx.VERTICAL)

        box.Add(makeArtButton, 0, wx.ALIGN_CENTER)
        box.Add(quitButton, 0, wx.ALIGN_CENTRE)

        box.SetSizeHints(self)
        self.SetSizer(box)

        self.Bind(wx.EVT_BUTTON, self.OnMakeArt, makeArtButton)
        self.Bind(wx.EVT_BUTTON, self.OnExit, quitButton)


    def OnExit(self, event):
        self.Close(True)


    def OnMakeArt(self, event):
        fileDialog = wx.FileDialog(self, "Open image file", wildcard="Image files (*.png;*.jpg)|*.png;*.jpg", style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST)
        if fileDialog.ShowModal() == wx.ID_OK:
            pathName = fileDialog.GetPath()
            saveDialog = wx.FileDialog(self, "Save ASCII art", wildcard="txt files (*.txt)|*.txt", style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT)
            if saveDialog.ShowModal() == wx.ID_OK:
                savePathName = saveDialog.GetPath()
                if makeArt(pathName, savePathName):
                    wx.MessageBox("Successfully converted image to ASCII art", "Success")


    def OnAbout(self, event):
        wx.MessageBox("This application makes ascii art out of images",
                      "About this program",
                      wx.OK|wx.ICON_INFORMATION)


if __name__ == "__main__":
    app = wx.App()
    frm = HelloFrame(None, title="Hello World")
    frm.Show()
    app.MainLoop()
