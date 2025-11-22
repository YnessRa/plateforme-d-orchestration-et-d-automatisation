import yaml
import jinja2
## Load the jinja2 environment, so Python knows how to interact with the template
from jinja2 import Environment, FileSystemLoader
## Set the environment to '.'
## This means that any file names used are in the current directory the script is located in
ENV = Environment(loader=FileSystemLoader('.'))
 
## Load the basic-baseline.j2 jinja2 template file
baseline = ENV.get_template("template.j2")
 
## Open the YAML file and render config

for x in ['PE21','PE22','PE41','PE42']:
	with open("./host_vars/"+x+".yml") as y:
	 host_obj = yaml.load(y)
	 f = open('config'+x+'.conf', 'w')
	 config = baseline.render(host_obj)
	 f.write(config)
	 f.close
	 
## End of Script