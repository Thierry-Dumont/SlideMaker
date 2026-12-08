import os
from jinja2 import Environment, FileSystemLoader
#
class ExceptSl(Exception):
    #
    # The common Exception, used everywhere.
    #
    def __init__(self, line,message):
        super().__init__(message)
        self.message = message
        self.line= line
    def __str__(self):
        Env= Environment(loader=FunctionLoader(load_template))
        template = Env.get_template('exception')
        #
        return template.render(di= self.__dict__)
