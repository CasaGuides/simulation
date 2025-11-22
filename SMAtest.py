os.system("rm -rf star*")

direction = "J2000 19h00m00.03s 26d00m00.0s" 
cl.addcomponent(dir=direction, flux=1.0, freq='245.0GHz',shape="Gaussian",minoraxis="3arcsec",majoraxis="7arcsec",positionangle="45deg")
ia.fromshape("starblob.im",[128,128,1,1],overwrite=True)
cs=ia.coordsys()
cs.setunits(['rad','rad','','Hz'])
cell_rad=qa.convert(qa.quantity("0.5arcsec"),"rad")['value']
cs.setincrement([-cell_rad,cell_rad],'direction')
cs.setreferencevalue([qa.convert("19h",'rad')['value'],qa.convert("26deg",'rad')['value']],type="direction")
cs.setreferencevalue("245GHz",'spectral')
cs.setincrement('1GHz','spectral')
ia.setcoordsys(cs.torecord())
ia.setbrightnessunit("Jy/pixel")
ia.modify(cl.torecord(),subtract=False)


default("simdata2")
project            =  "star"
modifymodel        =  False
skymodel           =  "starblob.im"
setpointings       =  True
ptgfile            =  "$project.ptg.txt"
integration        =  "10s"
direction          =  "J2000 19h00m00.03s 26d00m00.0s"
mapsize            =  "30arcsec"
pointingspacing    =  "30arcsec"
predict            =  True
refdate            =  "2012/05/21/22:05:00"
totaltime          =  "3600s"
antennalist        =  "/users/rindebet/casa/svn/data/alma/simmos/sma.compact.cfg"

image=True
cell='0.5arcsec'
imsize=[192,192]

analyze=True

graphics="both"
verbose=True
overwrite=True
go()


