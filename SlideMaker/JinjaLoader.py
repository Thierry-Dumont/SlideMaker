from jinja2 import Environment,FunctionLoader

# We use Jinja2 templates to create LaTeX.
# templates are in variables:

# The variables ---------->
beginslide='''
\\begin{frame}
{% if di.frametitle %}
\\frametitle{ {{di.frametitle}} }
{% endif %}'''


exception='''In source file:

-----------------------------------------------------------

line: {{di.line}}

An exception occured: {{di.message}}

-----------------------------------------------------------
'''

sumultiplebox='''{%- for su in dic -%}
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

graphics='''\\begin{center}
\\includegraphics[width={{dic.width}}\\linewidth]{ {{dic.path}} }

\\tiny{ {{dic.legend}} }
\\end{center}'''

susinglebox='''{% if su.pos == "centered" %}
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

susingle= '''{% if su.pos == "centered" %}
\\begin{center}
{{su.texte}}
\\end{center}
{% else %}
{{su.texte}}
{% endif %}'''
# Fin des  variables <----------
#------------------------------------------------------

def load_template(name):
    # See Jinja2 documentation.
    try:
        return eval(name)
    except:
        raise Exception(f"Template does not exists: {name}")
    

#     Using :             }
# env =  Environment(loader=FunctionLoader(load_template))
# env.get_template(name)

