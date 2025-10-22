from cmu_graphics import *
Rect(0,0,400, 400, fill=gradient( 'midnightBlue', 'black'))
Polygon(200, 200, 0,0, 80, 0, fill=gradient('dodgerBlue', 'black', start='bottom'))
Polygon(200, 200, 150, 0, 225, 0, fill=gradient('dodgerBlue', 'black', start='bottom'))
Polygon(200, 200, 300 ,0, 400, 0, fill=gradient('dodgerBlue', 'black', start='bottom'))
Polygon(200, 200, 0, 400, 80, 400, fill=gradient('dodgerBlue','black', start='top'))
Polygon(200, 200, 150, 400, 225, 400,  fill=gradient('dodgerBlue','black', start='top'))
Polygon(200, 200, 300, 400, 400, 400, fill=gradient('dodgerBlue','black', start='top'))

Star(50, 150, 16, 4, fill='azure', border='gold', borderWidth=1)
Star(350, 300, 16, 4, fill='azure', border='gold', borderWidth=1)

#body

Arc(85, 257, 50, 25, 0, 360, fill='darkOliveGreen')
Arc(315, 257, 50, 25, 0, 360, fill='darkOliveGreen')

Arc(120, 223, 105, 150, 295, 180,fill=gradient('yellowGreen', 'yellowGreen', 'oliveDrab', start='left')) #eyelidleft
Arc(276, 223, 99, 150, 295, 180, fill=gradient('yellowGreen', 'yellowGreen','oliveDrab', start='right')) #eyelidright
Arc(200, 260, 260, 160, 270, 180, fill=gradient('yellowGreen','oliveDrab', 'darkOliveGreen', start='top')) #head
Arc(200, 245, 295, 100, 105, 150, fill=gradient('lemonChiffon', 'darkOliveGreen', 'oliveDrab', start='top'))

#eyes
Arc(118, 191, 55, 78, 185, 360, fill='lightYellow')
Arc(117, 200, 55, 93, -5, 360, fill='black')

Arc(282, 191, 55, 78, 185, 360, fill='lightYellow')
Arc(283, 200, 55, 93, 185, 360, fill="black")

Arc(285, 200, 110, 90, -5, 180, fill=gradient('orange', 'red', 'darkRed'))
Arc(115, 200, 110, 90, 185, 180, fill=gradient('orange', 'red', 'darkRed'))
Arc(285, 200, 45, 90, 185, 360, fill=gradient('orange', 'red', 'darkRed'))
Arc(115, 200, 45, 90, -5, 210, fill=gradient('orange', 'red', 'darkRed'))

#pupils
Arc(325, 200, 15, 40, -5, 180)
Arc(75, 200, 15, 40, 185, 180)
Circle(110, 187, 3, fill="white", border='moccasin', borderWidth=1)
Circle(291, 187, 3, fill="white", border='moccasin', borderWidth=1)

#tongue
mid=Rect(166, 248, 65, 60, fill=gradient('paleVioletRed', 'pink','paleVioletRed', start='left')) 
bot=Circle(198.5, 300, 33, fill=gradient('pink', 'paleVioletRed'))
top=Polygon(166, 248, 200, 245, 231, 248, fill=gradient('paleVioletRed', 'pink','paleVioletRed', start='left'))

frogTongue= Group(bot, mid, top)
def onMousePress(mouseX, mouseY):
    if frogTongue.hits(mouseX, mouseY):
        if frogTongue.visible == True:
            frogTongue.visible = False
        else:
            frogTongue.visible = True
            
Label('Click My Mouth!', 200, 90, size=50, fill=gradient('red','orange', 'red'), border='darkRed',borderWidth=1)    
cmu_graphics.run()