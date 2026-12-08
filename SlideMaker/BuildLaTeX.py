import os
from jinja2 import Environment, FileSystemLoader
from dataclasses import asdict
import pypandoc as pdoc
from .Except import ExceptSl
from .JinjaLoader import *
#
kwgraph=["path","width","legend"]
#
def slide2latex(sl):
    #
    # Create LaTeX from a "slide" object sl.
    #
    # Le tire (éventuel)  --->
    Env= Environment(loader=FunctionLoader(load_template))
    template = Env.get_template('beginslide')
    if sl.Titre!="":
        d={"frametitle":sl.Titre}
    else:
        d={}
    LaTeX=[template.render(di=d)]
    # <----- titre
    dsubs={}
    for x in sl.subs:
        dsubs.setdefault(x.line,[]).append(x)
    #
    for k in sorted(dsubs.keys()):
 
        l=BuildLaTeXMultiple(dsubs[k])
        LaTeX.append(l)
        #
    ## end slide --------------------
    LaTeX.append("\\end{frame}")
    # <----(end)
    texte = "".join(LaTeX)
    
    return texte


def BuildLaTeXMultiple(sumultiple) :
    Env= Environment(loader=FunctionLoader(load_template))
    template = Env.get_template('beginslide')
    all= sorted([asdict(su)  for su in sumultiple],
                key = lambda x: (x["line"],x["col"]))
    l=sum(float(x["width"]) for x in all)

    GenLaTeX=[]
    for x in all:
        x["width"]/= 1.01*l
        if x["boxed"]:
            x["minipage"]="boxedminipage"
        else:
            x["minipage"]="minipage"
        if x["pos"] == "":
            x.pop("pos")
        if x["inside_pos"] == "":
            x.pop("inside_pos")
        if x["type"] != "tex":
            if x["type"] == "md":
                formatin= "markdown"
            else:
                formatin= x["type"]
            converted=pdoc.convert_text(source=x["texte"],format= formatin,
                                   to="latex")
            x["texte"]= converted
        if x["boxed"]:
            x["minipage"]="boxedminipage"
        else:
            x["minipage"]="minipage"
        if x["width"]==1.:
            template = Env.get_template('susingle')
        else:
            template = Env.get_template('susinglebox')
    
        GenLaTeX.append(template.render({"su": x }).
                        replace("{ ","{").replace(" }","}"))
    #
    return "\\hfill".join(x.strip() for x in GenLaTeX)

def tographics(line,su):
    #
    # add a graphic to a slide part su.
    #
    c1= line.find("{")
    c2= line.find("}")
    if c1*c2<0:
        raise ExceptSl(line=line,message="(image) missing one of ({ })")
    elif c2<c1:
            raise ExceptSl(line=line,message="(image) problem with { and } order")
    elif c1>0 and c2> c1:
        l1=line[c1+1:c2].split(",")
        dic={"width":"1."}
        for x in l1:
            cc=x.split("=")
            if not cc[0] in kwgraph:
                raise ExceptSl(line=line,
                                message=f"image, bad keyword {cc[0]}")
            else:
                dic[cc[0]] = cc[1]
        #
        Env= Environment(loader=FunctionLoader(load_template))
        template = Env.get_template('graphics')
        LaTeX=template.render({"dic": dic})
        su.texte= f"{su.texte}\n{LaTeX}"
