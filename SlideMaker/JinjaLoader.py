from jinja2 import Environment,FunctionLoader

# We use Jinja2 templates to create LaTeX.
# templates are stored in variables:

# The variables -------------------------------------------

#
beginslide ='''
\\begin{frame}
{% if di.frametitle %}
\\frametitle{ {{di.frametitle}} }
{% endif %}'''

#
exception = '''In source file:

-----------------------------------------------------------

line: {{di.line}}

An exception occured: {{di.message}}

-----------------------------------------------------------
'''

#
sumultiplebox ='''{%- for su in dic -%}
\\begin{ {{su.minipage}} }{ {{su.width}} \\linewidth}
{% if su.inside_pos %}
\\begin{ {{su.inside_pos}} }
{% endif %}
{{su.texte}}
{% if su.inside_pos %}
\\end{ {{su.inside_pos}} }
{% endif %}
\\end{ {{su.minipage}} }
{% endfor %}'''

#
graphics = '''\\begin{center}
\\includegraphics[width={{dic.width}}\\linewidth]{ {{dic.path}} }

\\tiny{ {{dic.legend}} }
\\end{center}'''

#
susinglebox ='''{% if su.pos == "centered" %}
\\begin{center}
\\begin{ {{su.minipage}} }{ {{su.width}}\\linewidth}
{{su.texte}}
\\end{ {{su.minipage}} }
\\end{center}
{% else %}
\\begin{ {{su.minipage}} }{ {{su.width}} \\linewidth}
{{su.texte}}
\\end{ {{su.minipage}} }
{% endif %}
'''

#
susingle = '''{% if su.pos == "centered" %}
\\begin{center}
{{su.texte}}
\\end{center}
{% else %}
{{su.texte}}
{% endif %}'''

# Not a template ! but a convenienr way to strore a file, and yo
# recover it. Here, a LaTeX "file" which includes (\input) the generated LaTeX.
mainlatex= r'''
\documentclass[11pt]{beamer}
\usetheme{moloch}
\setbeamercolor{title}{fg=red!80!black}
\usepackage{graphicx,boxedminipage,xcolor,caption,subcaption,hyperref,bookmark}
\usepackage[scheme=plain]{ctex}
\usepackage[french]{babel}
\usepackage{amsmath}
\usepackage{fontscale}
\usepackage{fancybox}
\usepackage{emoji}
\definecolor{UBCgrey}{rgb}{0.9, 0.9, 0.9} % UBC Grey (secondary)
\setbeamercolor{frametitle}{fg = blue, bg = UBCgrey}
\usepackage{csquotes}
\usepackage{emoji}
\usepackage{tikz}
\definecolor{ForestGreen}{rgb}{0.0, 0.27, 0.13}
\newcommand\blue[1] 
               {\textcolor{blue}{#1}}
\newcommand\red[1] 
{\textcolor{red}{#1}}
\graphicspath{{Images/}}
\begin{document}
\input{BeamerSlides}
\end{document}

'''

#
# End of templates <----------
#------------------------------------------------------------------

def load_template(name):
    # See Jinja2 documentation.
    try:
        return eval(name)
    except:
        raise Exception(f"Template does not exists: {name}")
    

#     Using :             }
# env =  Environment(loader=FunctionLoader(load_template))
# env.get_template(name)

