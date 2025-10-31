import maya.cmds as cmds
from PySide6 import QtCore, QtWidgets, QtGui
from shiboken6 import wrapInstance
import maya.OpenMayaUI as omui
import os


class SimpleWindow(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)


        self.setObjectName("MonsterHunterIndexDialog") 

        self.resize(1200, 700)
        self.setWindowTitle('Monster Hunter Data')

    
        self.mainLayout = QtWidgets.QHBoxLayout()
        self.setLayout(self.mainLayout)
        self.setStyleSheet("background-color: #003375;")  

        self.sidebarLayout = QtWidgets.QVBoxLayout()
        self.sidebar = QtWidgets.QFrame()
        self.sidebar.setLayout(self.sidebarLayout)
        self.sidebar.setFixedWidth(150)  
        self.sidebar.setStyleSheet("background-color: #0084D1; color: white;")

        self.btn1 = QtWidgets.QPushButton("")
        self.btn1.setIcon(QtGui.QIcon("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/icon/zinogre.png"))
        self.btn1.setIconSize(QtCore.QSize(80,80))
        self.btn1.setStyleSheet("background-color: #FFEE00; color: white; border-radius: 5px;")
        self.btn1.clicked.connect(lambda: (cmds.file(new=True, force=True),
                                   cmds.file("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/zinogre.fbx", i=True)))

        self.btn2 = QtWidgets.QPushButton("")
        self.btn2.setIcon(QtGui.QIcon("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/icon/Rathalos.webp"))
        self.btn2.setIconSize(QtCore.QSize(80,80))
        self.btn2.setStyleSheet("background-color: #750800; color: white; border-radius: 5px;")
        self.btn2.clicked.connect(lambda: (cmds.file(new=True, force=True),
                                   cmds.file("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/Rathalos.fbx", i=True)))

        self.btn3 = QtWidgets.QPushButton("")
        self.btn3.setIcon(QtGui.QIcon("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/icon/Lagiacrus.png"))
        self.btn3.setIconSize(QtCore.QSize(80,80))
        self.btn3.setStyleSheet("background-color: #005275; color: white; border-radius: 5px;")
        self.btn3.clicked.connect(lambda: (cmds.file(new=True, force=True),
                                    cmds.file("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/Lagiacrus.fbx", i=True)))

        self.btn4 = QtWidgets.QPushButton("")
        self.btn4.setIcon(QtGui.QIcon("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/icon/Pukei-Pukei.webp"))
        self.btn4.setIconSize(QtCore.QSize(80,80))
        self.btn4.setStyleSheet("background-color: #007502; color: white; border-radius: 5px;")
        self.btn4.clicked.connect(lambda: (cmds.file(new=True, force=True),
                                            cmds.file("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/Pukei-Pukei.fbx", i=True)))

        self.btn5 = QtWidgets.QPushButton("")
        self.btn5.setIcon(QtGui.QIcon("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/icon/velkhana.png"))
        self.btn5.setIconSize(QtCore.QSize(80,80))
        self.btn5.setStyleSheet("background-color: #00ABD1; color: white; border-radius: 5px;")
        self.btn5.clicked.connect(lambda: (cmds.file(new=True, force=True),
                                            cmds.file("C:/Users/Maytanee/Documents/maya/2025/scripts/MonsterIndex/Velkhana.fbx", i=True)))

        self.sidebarLayout.addWidget(self.btn1)
        self.sidebarLayout.addWidget(self.btn2)
        self.sidebarLayout.addWidget(self.btn3)
        self.sidebarLayout.addWidget(self.btn4)
        self.sidebarLayout.addWidget(self.btn5)
        self.sidebarLayout.addStretch()
        
        self.viewportFrame = self.createViewport() 
        self.mainLayout.addWidget(self.sidebar)        
        self.mainLayout.addWidget(self.viewportFrame)

    
    def createViewport(self):
        if cmds.paneLayout("MonsterViewportLayout", exists=True):
            cmds.deleteUI("MonsterViewportLayout", layout=True)

        layout_name = cmds.paneLayout("MonsterViewportLayout", configuration='single')
        panel_name = cmds.modelPanel(parent=layout_name)
        cmds.modelPanel(panel_name, e=True, menuBarVisible=False, tearOff=False,)

        try:
            model_editor = cmds.modelPanel(panel_name, q=True, modelEditor=True)
            cmds.modelEditor(model_editor,
                             e=True,
                             displayAppearance='smoothShaded',
                             wireframeOnShaded=False,
                             displayTextures=True,
                             transparencyAlgorithm='alphaCut',
                             rendererName='vp2Renderer',
                             grid=False
                             )

        except Exception as e:
            print("Error setting viewport:", e)
        try:
            for hud in cmds.headsUpDisplay(lh=True):
                cmds.headsUpDisplay(hud, remove=True)
        except:
            pass

        ptr = omui.MQtUtil.findControl(layout_name)
        if ptr:
            viewport_widget = wrapInstance(int(ptr), QtWidgets.QWidget)
        else:
            viewport_widget = QtWidgets.QWidget()

        return viewport_widget

def run():
    global ui
    try:
        ui.close()
    except:
        pass


    ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
    ui = SimpleWindow(parent=ptr)
    ui.show()
