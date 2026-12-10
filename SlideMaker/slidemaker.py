#!./venv/bin/python3
from dataclasses import dataclass,field,asdict
import sys
from .BuildLaTeX import *
from .Except import ExceptSl
from .JinjaLoader import *
#
kws=["\\first_page","\\slide","\\endslide","\\sub","\\image"]
kwsub=["width","pos","type","inside_pos","boxed"]

@dataclass
class slide:
    # Slides: corespond to beamer frames.
    Titre: str  #= field(default="")
    # parts of a frame:
    subs: list[sub]#= field(default_factory =  sub("",""))
    #
@dataclass
class sub:
    #
    # Subpart of a frame
    #
    entete: str # -> frametitle in beamer
    # position
    line: int   = field(default=-1)
    col: int    = field(default=1)
    # options:
    modifier: str  = field(default="")
    
    width: float = field(default=1.)
    pos: str = field(default= "") # 
    type: str = field(default="md")
    inside_pos: str = field(default= "") #disposition of material inside
    boxed: bool = field(default= False) # make a boxedminipage or not
    texte: str  = field(default="") # texte of the part.
    
    def __init__(self,entete,text):
        self.entete = entete.replace("\n","")
        self.texte=text#.replace("\n","")
    def __lt__(self,o):
        return (self.line,self.col)<= (o.line,o.col)
    def parsemodifier(self,mtexte):
        #
        # Parse the [....] part
        #
        ks= mtexte.split(",")
        for x in ks:
            s=x.strip().split("=")
            if len(s)!=2:
                raise ExceptSl(line=mtexte,message=  "it lacks an '='")
            else:
                match s[0]:
                    case "width":
                        try:
                            self.width= float(s[1])
                        except:
                            raise ExceptSl(line=x,message="some of the characters must be digits")
                    case "pos":
                        self.pos= s[1]
                    case "type":
                        if not s[1] in ("tex","md"):
                            raise ExceptSl(line=x,
                                           message=f"Unknown type: ,{s[0]}")
                        else:
                            self.type=s[1]
                    case "inside_pos":
                        self.inside_pos = s[1]
                    case "boxed":
                        dbool = {"True":True,"False":False}
                        try:
                            self.boxed= dbool[s[1]]
                        except:
                            raise ExceptSl(line=x,
                                           message="boxed must be True or False")
                    case _:
                        raise  ExceptSl(line=mtexte,message=
                                        f"Unknown keyword: {s[0]}")
            
    def parseline(self):
        #
        # parse a line \\sub[...]{...}
        #
        c1= self.entete.find("[")
        c2= self.entete.find("]")
        if c1*c2<0:
            raise ExceptSl(line=self.entete,message="missing one of ([ ])")
        elif c2<c1:
            raise ExcepSl(line=self.entete,message="problem with [ and ] order")
        elif c1>0 and c2> c1:
            self.modifier= self.entete[c1+1:c2]
            self.parsemodifier( self.modifier)
        #
        lc1= self.entete.find("{")
        lc2= self.entete.find("}")
        if lc1*lc2<0:
            raise ExceptSl(line=self.entete,message="missing one of ({ })")
        elif lc2<lc1:
            raise ExcepSl(line=self.entete,message="problem with { and } order")
        elif lc1>0 and lc2> c1:
            lc =  self.entete[lc1+1:lc2].split(",")
            if not all(x.isdigit() for x in lc):
                raise ExcepSl(line=self.entete,message=
                              "some of the characters must be digits")
            
            self.line= int(lc[0])
            if len(lc)==2:
                self.col= int(lc[1])

def limits(lines):
    #
    # The data file as special lines lile \\sub, \\slide and so on.
    # Compute the rank of these lines in ... lines.
    #
    posk=[]
    i=0
    for l  in lines:
        if any(x in l for x in kws):
            posk.append(i)
        i+=1
    return posk
def extract_slide_material(ip0,lims,lines):
    #
    # Extract from the data file alle the material correponding to one
    # slide
    #
    a_slide_is_growing = False
    ip = ip0
    while True:
        s=lines[lims[ip]]
        if "\\first_page" in s:
            texte="".join(lines[lims[ip]+1:lims[ip+1]])+"\n\\maketitle\n"
            su= sub(entete="",text=texte)
            su.type="tex"
            sl=slide(Titre="",subs=[su])
            return  ip,sl,[su]
        if "\\slide" in s and not "\\endslide" in s:
            if a_slide_is_growing :
                raise ExceptSl(line=s,
                               message="a slide already under construction")
            else:
                titre= "".join(l for l in lines[lims[ip]+1:lims[ip+1]])
                a_slide_is_growing= True
                subslist=[]
                newslide=slide(Titre=titre,subs=subslist)
                ip+=1
        elif "\\sub" in s:
            if not a_slide_is_growing:
                raise ExceptSl(line=s,
                               message="must be in an under contruction slide")
            else:
                text= "".join(l for l in lines[lims[ip]+1:lims[ip+1]])
                subslist.append(sub(entete=s,text=text))
                ip+=1
        elif  "\\endslide" in s:
                a_slide_is_growing = False
                break
        elif "\\image" in s:
            if not a_slide_is_growing:
                raise ExcepSl(line=s,
                              message="images: must be inserted in a slide")
            else:
                tographics(s,subslist[-1])
                ip+=1
        if ip == len(lims):
            break
    a_slide_is_growing = False
    finish_slide(newslide,subslist)
    return ip,newslide,subslist

            
def finish_slide(sld,subs):
    sld.subs= sorted(subs)
    for s in sld.subs:
        s.parseline()

# ----------------------main -------------------------
def main():
    if len(sys.argv) >1:
        Source= sys.argv[1]
    else:
        Source= input("Source file?")
    with open(Source.strip()) as f:
        lines=[l for l in f.readlines() if l[0]!="%"]# avoid comments lines.

    print('Using file: "',Source,'".')
        
    kwl=limits(lines)
    #
    # generate LaTeX file:
    #
    created= "BeamerSlides.tex"
    with open(created,"w") as flatex:
        ip=0
        while ip< len(kwl):
            #
            ip,sl,su=extract_slide_material(ip,kwl,lines)
            #
            LaTeX= slide2latex(sl)
            #
            flatex.write(LaTeX)
            flatex.write("\n")
            ip+=1
    #
    print(created, "was created.")
    with open("master.tex","w") as f:
        f.write(load_template("mainlatex"))# not a real template
    print("master.tex was created")
    print("end.")
