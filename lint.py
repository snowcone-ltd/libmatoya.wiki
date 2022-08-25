import json
import os

def get_lines(name):
	with open(name) as f:
		return f.readlines()

def get_source_files():
	files = []

	for ents in os.walk('../libmatoya/src'):
		for f in ents[2]:
			files.append(ents[0] + '/' + f)

	return files

def clean_func(func):
	return func.replace('MTY_EXPORT', '') \
		.replace('\n', ' ') \
		.replace('\t', ' ') \
		.replace('  ', ' ') \
		.replace(';', '') \
		.replace(' {', '') \
		.strip() \
		.replace(' * ', ' *')

def get_funcs(lines):
	funcs = {}
	cur_func = ''
	in_func = False
	i = 1

	for line in lines:
		if line.find('MTY_EXPORT') == 0:
			in_func = True

		if in_func:
			cur_func += line

			if line.find(';') != -1:
				funcs[clean_func(cur_func)] = i
				i += 1
				cur_func = ''
				in_func = False

	return funcs

def get_impl_funcs(fname, lines, pfuncs):
	funcs = []
	cur_func = ''
	in_func = False
	pfile = False
	rel_ord = 0

	for line in lines:
		is_define = line[0] == '#'
		has_open_paren = line.find('(') != -1
		no_tab = line.find('\t') == -1
		is_static = line.find('static') == 0
		is_js = line.find('function') == 0

		if not is_define and has_open_paren and no_tab and not is_static and not is_js:
			tmp = line.replace('*', '')
			s = tmp.split(' ')
			if len(s) > 1 and s[1].find('MTY_') == 0:
				in_func = True

		if in_func:
			cur_func += line
			if line.find('{') != -1:
				cfunc = clean_func(cur_func)

				if not pfuncs.get(cfunc):
					if not pfile:
						print(fname)
						pfile = True
					print('\t SIG: ', cfunc)

				else:
					if pfuncs[cfunc] < rel_ord:
						if not pfile:
							print(fname)
							pfile = True
						print('\t ORD %d: ' % (pfuncs[cfunc] - rel_ord), cfunc)

					rel_ord = pfuncs[cfunc]

				cur_func = ''
				in_func = False

if os.name == 'posix':
	os.system('clear')
else:
	os.system('cls')

lines = get_lines('../libmatoya/src/matoya.h')
files = get_source_files()
pfuncs = get_funcs(lines)

for f in files:
	lines = get_lines(f)
	if f.find('matoya.h') == -1:
		get_impl_funcs(f, lines, pfuncs)
