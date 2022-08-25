import re
import os
import json


# Platform images

PLATFORM_PNG = {
	'Windows': '<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />',
	'macOS': '<img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />',
	'Android': '<img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />',
	'Linux': '<img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />',
	'Web': '<img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />'
}


# Common

CUR_TOKEN = ''
CUR_PARAM = ''
PMODULE = ''
TOKENS = {}
PARAMS = {}

def get_lines():
	with open('../libmatoya/src/matoya.h') as f:
		return f.readlines()

def squish_line_doc(lines):
	new_lines = []

	for line in lines:
		ls = line.strip()
		if ls.find('///<') == 0:
			new_lines[-1] += ' ' + ls[4:].strip()
		else:
			new_lines.append(line)

	return new_lines

def get_name(line):
	x = len(line) - 1

	while x >= 0:
		if line[x] == ' ':
			break;

		x -= 1

	return line[x + 1:-1]

def get_typed_arg(arg):
	x = len(arg) - 1

	while x >= 0:
		if arg[x] == '*' or arg[x] == ' ':
			break

		x -= 1

	p0 = arg[:x + 1].replace(';', '').strip()
	p1 = arg[x + 1:].replace(';', '').strip()

	return p0, p1

def reset_module():
	global TOKENS

	TOKENS['mbrief'] = ''
	TOKENS['mdetails'] = ''
	TOKENS['msupport'] = ''

def reset_entity():
	global TOKENS
	global PARAMS

	TOKENS['brief'] = ''
	TOKENS['details'] = ''
	TOKENS['returns'] = ''
	TOKENS['support'] = ''

	PARAMS = {}

def scan_tokens(line):
	global TOKENS
	global PARAMS
	global CUR_TOKEN
	global CUR_PARAM

	TOKENS['line_doc'] = ''

	if line.find('//-') == 0 or line.find('///') == 0:
		p = 3
		s = line.split(' ')

		if len(s) > 1 and s[1] and (s[1][0] == '#' or s[1][0] == '@'):
			CUR_TOKEN = s[1][1:]

			if CUR_TOKEN == 'brief':
				reset_entity()

			if CUR_TOKEN.find('param') != -1:
				CUR_PARAM = s[2]
				PARAMS[CUR_PARAM] = ''
				p = line.find(s[2]) + len(s[2])

			else:
				TOKENS[CUR_TOKEN] = ''
				p = line.find(s[1]) + len(s[1])

		if CUR_TOKEN.find('param') != -1:
			PARAMS[CUR_PARAM] += ' ' + line[p:].strip()
			PARAMS[CUR_PARAM] = PARAMS[CUR_PARAM].strip().replace('\\n', '\n')

		else:
			TOKENS[CUR_TOKEN] += ' ' + line[p:].strip()
			TOKENS[CUR_TOKEN] = TOKENS[CUR_TOKEN].strip().replace('\\n', '\n')

def scan_line_doc(line):
	global TOKENS

	ldoc = line.find('///<')
	if ldoc != -1:
		TOKENS['line_doc'] = line[ldoc + 5:].strip()
		line = line[:ldoc].strip()

	return line

def add_entity_info(ent):
	for t in ['brief', 'details', 'support', 'returns']:
		if TOKENS.get(t):
			ent[t] = TOKENS[t]

def get_module():
	global PMODULE

	module = TOKENS['module']
	if module != PMODULE:
		reset_module()
		reset_entity()

	PMODULE = module

	return module


# Module Info

def get_modules(lines):
	minfo = {}

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)

		if not TOKENS.get('module'):
			continue

		module = get_module()

		if not minfo.get(module):
			minfo[module] = {}

		if TOKENS.get('mbrief'):
			minfo[module]['mbrief'] = TOKENS['mbrief']

		if TOKENS.get('mdetails'):
			minfo[module]['mdetails'] = TOKENS['mdetails']

		if TOKENS.get('msupport'):
			minfo[module]['msupport'] = TOKENS['msupport']

	return minfo


# Functions

def get_funcs(root, lines, fptrs=False):
	in_func = False
	first_line = False
	cur_func = {}
	new_lines = []
	module = ''

	ret = ''
	func = ''

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)

		module = get_module()

		if re.search('\(\*', l) if fptrs else re.match('^MTY_EXPORT', l):
			in_func = True
			first_line = True

		if in_func:
			l = l.replace('\t', ' ')

			if fptrs:
				l = l.replace('typedef ', '')

				if first_line:
					retp = l.find('(*')
					ret = l[:retp].strip()
					l = l[retp + 2:]

				l = l.replace(')(', '(')
				l = l.replace('(*', '')

				func += l;

			else:
				l = l.replace('MTY_EXPORT ', '')

				if first_line:
					ret = l
				else:
					func += l

			if ';' in l:
				func = func.replace(';', '')
				argp = func.find('(')
				args = func[argp + 1:-1].split(',')
				name = func[:argp]

				pargs = []
				for arg in args:
					t, n = get_typed_arg(arg)

					pargs.append({
						'type': t,
						'name': n,
						'brief': PARAMS.get(n, ''),
					})

				tag = 'function_typedefs' if fptrs else 'functions'

				if not root[module].get(tag):
					root[module][tag] = []

				cur_func['name'] = name
				cur_func['type'] = ret
				cur_func['args'] = pargs
				add_entity_info(cur_func)

				if not fptrs:
					if not cur_func.get('support') and root[module].get('msupport'):
						cur_func['support'] = root[module]['msupport']

					elif not cur_func.get('support'):
						cur_func['support'] = TOKENS['fsupport']

				root[module][tag].append(cur_func)

				reset_entity()
				in_func = False
				cur_func = {}

				ret = ''
				func = ''

			first_line = False
		else:
			new_lines.append(line)

	return new_lines


# Enums

def get_enums(root, lines):
	new_lines = []
	in_enum = False
	first_line = False
	enum = []

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)
		l = scan_line_doc(l)

		module = get_module()

		if re.match('^typedef enum', l):
			first_line = True
			in_enum = True

		if in_enum:
			if re.match('^}.*?;', l):
				ename = get_name(l)

				if not root[module].get('enums'):
					root[module]['enums'] = []

				ent = {'name': ename, 'values': enum}
				add_entity_info(ent)

				root[module]['enums'].append(ent)

				reset_entity()
				in_enum = False
				enum = []

			elif not first_line:
				l = l.replace(',', '')
				l = l.strip()
				tok = l.split('=')
				name = tok[0].strip()
				val = tok[1].strip()

				if name.find('MAKE_32') == -1:
					enum.append({
						'name': name,
						'value': val,
						'brief': TOKENS['line_doc'],
					})

			first_line = False

		else:
			new_lines.append(line)

	return new_lines


# Typedefs

def get_typedefs(root, lines):
	new_lines = []

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)

		module = get_module()

		if re.match('^typedef', l):
			l = l.replace(';', '')

			if not root[module].get('typedefs'):
				root[module]['typedefs'] = []

			n = l.split(' ')
			root[module]['typedefs'].append([n[2], n[1]])

		else:
			new_lines.append(line)

	return new_lines


# Constants

def get_constants(root, lines):
	new_lines = []

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)
		l = scan_line_doc(l)

		module = get_module()

		if re.match('^#define', l) and l.find('\\') == -1:
			if not root[module].get('defines'):
				root[module]['defines'] = []

			n = re.split('\s+', l, 2)
			root[module]['defines'].append({
				'name': n[1],
				'value': n[2],
				'brief': TOKENS['line_doc'],
			})

		else:
			new_lines.append(line)

	return new_lines


# Structs

def get_contexts(root, lines):
	new_lines = []

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)

		module = get_module()

		if re.match('^typedef struct .*?;', l):
			if not root[module].get('contexts'):
				root[module]['contexts'] = []

			root[module]['contexts'].append(get_name(l))

		else:
			new_lines.append(line)

	return new_lines

def get_structs(root, lines):
	new_lines = []
	members = []
	in_struct = False
	structs = {}

	for line in lines:
		l = line.replace('\n', '')
		scan_tokens(l)
		l = scan_line_doc(l)

		module = get_module()

		if re.match('^typedef struct', l):
			first_line = True
			in_struct = True

		if in_struct:
			if re.match('}.+?;', l):
				sname = get_name(l)

				if not root[module].get('structs'):
					root[module]['structs'] = []

				ent = {'name': sname, 'members': members}
				add_entity_info(ent)

				root[module]['structs'].append(ent)

				reset_entity()
				in_struct = False
				members = []

			# Begin union
			elif l.find('union {') != -1:
				members.append({'type': 'UNION_BEGIN', 'name': '', 'brief': ''});

			# End union
			elif l.find('};') != -1:
				members.append({'type': 'UNION_END', 'name': '', 'brief': ''});

			elif not first_line:
				t, n = get_typed_arg(l)
				members.append({'type': t, 'name': n, 'brief': TOKENS['line_doc']});

			first_line = False

		else:
			new_lines.append(line)

	return new_lines


# Wikify

KEYWORDS = [
	'MTY_Log',
	'MTY_LogFatal',

	'va_list',
	'struct',
	'union',
	'true',
	'false',
	'stdout',
	'stderr',
	'libmatoya',

	'NULL',
	'const',
	'bool',
	'float',
	'char',
	'int8_t',
	'uint8_t',
	'INT8_MAX',
	'INT8_MIN',
	'UINT8_MAX',
	'int16_t',
	'uint16_t',
	'INT16_MAX',
	'INT16_MIN',
	'UINT16_MAX',
	'int32_t',
	'uint32_t',
	'INT32_MAX',
	'INT32_MIN',
	'UINT32_MAX',
	'int64_t',
	'uint64_t',
	'INT64_MAX',
	'INT64_MIN',
	'UINT64_MAX',
]

def make_links(root):
	links = {}

	for kw in KEYWORDS:
		links[kw] = ''

	for module, info in root.items():
		for ent in info.get('functions', []):
			name = ent['name']
			links[name] = name

		for ent in info.get('structs', []):
			name = ent['name']
			links[name] = name

		for ent in info.get('enums', []):
			name = ent['name']
			links[name] = name

			for v in ent['values']:
				links[v['name']] = name

		for ent in info.get('function_typedefs', []):
			name = ent['name']
			links[name] = name

		for ent in info.get('typedefs', []):
			links[ent[0]] = '%s#basic-typedefs' % module

		for ent in info.get('defines', []):
			name = ent['name']
			links[name] = '%s#literals' % module

		for ent in info.get('contexts', []):
			links[ent] = ''

	links['MTY_Context'] = 'Generic-Objects'
	links['MTY_Device'] = 'Generic-Objects'
	links['MTY_Surface'] = 'Generic-Objects'

	return links

def wikify_entry(links, entry):
	s = entry.split(' ')
	ns = []

	for t in s:
		ct = t.replace('.', '')
		ct = ct.replace(',', '')
		ct = ct.replace('"', '')
		ct = ct.replace('\n', '')

		if links.get(ct, None) != None:
			if links[ct]:
				t = t.replace(ct, '[`%s`](%s)' % (ct, links[ct]))
			else:
				t = t.replace(ct, '`%s`' % ct)

		ns.append(t)

	r = ' '.join(ns)

	# Exception?!
	return r.replace('Generic Objects', '[Generic Objects](Generic-Objects)')

def wikify(root, links):
	for k, v in root.items():
		if isinstance(v, dict):
			wikify(v, links)
		elif isinstance(v, list):
			for item in v:
				if isinstance(item, dict):
					wikify(item, links)
		else:
			if k in ['brief', 'details', 'returns', 'mbrief', 'mdetails']:
				root[k] = wikify_entry(links, v)

# Output

def page_header(ent):
	f = open('doc/%s.md' % ent['name'], 'w')

	if ent.get('brief'):
		f.write('%s  \n\n' % ent['brief'])

	if ent.get('details'):
		f.write('%s  \n\n' % ent['details'])

	return f

def page_footer(f, module):
	f.write('## See also  \n')
	f.write('[Module: %s](%s)  \n\n' % (module, module))

def get_link_tok(typ):
	linked = ''
	for tok in typ.split(' '):
		if links.get(tok):
			linked = links[tok]

	return linked

def output_typed_name(links, f, tn):
	linked = get_link_tok(tn['type'])

	if linked:
		f.write('**`%s` ([`%s`](%s))**  \n\n%s  \n###  \n' % (tn['name'], tn['type'], linked, tn['brief']))
	elif tn['type']:
		f.write('**`%s` (`%s`)**  \n\n%s  \n###  \n' % (tn['name'], tn['type'], tn['brief']))
	else:
		f.write('**`%s`**  \n\n%s  \n###  \n' % (tn['name'], tn['brief']))

def output_func(links, module, func, fptrs=False):
	f = page_header(func)

	ptr_type = func['type'][-1] == '*'

	if fptrs:
		f.write('```C  \ntypedef %s%s(*%s)(' % (func['type'], '' if ptr_type else ' ', func['name']))

	else:
		f.write('```C  \n%s%s%s(' % (func['type'], '' if ptr_type else ' ', func['name']))

	args = func['args']

	has_args = args[0]['name'] != 'void'
	has_ret = func['type'] != 'void'

	if not has_args:
		f.write('void')

	else:
		max_type = 0
		for arg in args:
			if len(arg['type']) > max_type:
				max_type = len(arg['type'])

		for x in range(0, len(args)):
			if x == 0:
				f.write('\n')

			arg = args[x]
			p = '    '

			if arg['type']:
				p += ('{:<%d}' % (max_type + 1)).format(arg['type'])

			p += arg['name']
			p += ',' if x < len(args) - 1 else ''
			p += '\n'

			f.write(p)

	f.write(');\n```  \n')

	if has_args:
		f.write('## Parameters  \n')
		for arg in func['args']:
			output_typed_name(links, f, arg)

	if has_ret:
		f.write('## Return value  \n')
		linked = get_link_tok(func['type'])
		if linked:
			f.write('**[`%s`](%s)**  \n\n' % (func['type'], linked))
		else:
			f.write('**`%s`**  \n\n' % func['type'])

		if func.get('returns'):
			f.write('%s  \n' % func['returns'])
		else:
			b = func['brief']
			b = b.replace('Create a', '').strip()
			b = b.replace('Create an', '').strip()
			b = b.replace('Get an', '').strip()
			b = b.replace('Get a', '').strip()
			b = b.replace('Get the', '').strip()
			b = b.replace('Fill an', '').strip()
			b = b.replace('Fill a', '').strip()
			b = b.replace('Check if an', '').strip()
			b = b.replace('Check if a', '').strip()
			b = b.replace('Check if the', '').strip()
			b = b.replace('Check if', '').strip()
			b = b[0].upper() + b[1:]
			f.write('%s  \n' % b)

	if not fptrs:
		f.write('## Platform support  \n')
		for plat in func['support'].split():
			f.write('%s&nbsp;&nbsp; ' % PLATFORM_PNG[plat])
		f.write(' \n')

	page_footer(f, module)

def output_struct(links, module, struct):
	f = page_header(struct)

	f.write('```C  \ntypedef struct {\n')

	members = struct['members']

	max_type = 0
	for m in members:
		if len(m['type']) > max_type:
			max_type = len(m['type'])

	in_union = False

	for m in members:
		t = 'union {' if m['type'] == 'UNION_BEGIN' else '};' if m['type'] == 'UNION_END' else m['type']

		if m['type'] == 'UNION_END':
			in_union = False

		f.write('    ')
		if in_union:
			f.write('    ')

		f.write(('{:<%d}' % (max_type + 1)).format(t))
		if m['name']:
			f.write('%s;\n' % m['name'])
		else:
			f.write('\n')

		if m['type'] == 'UNION_BEGIN':
			in_union = True

	f.write('} %s;\n```  \n' % struct['name'])

	f.write('## Members  \n')
	for m in members:
		if m['type'] and m['name']:
			output_typed_name(links, f, m)

	page_footer(f, module)

def output_enum(module, enum):
	f = page_header(enum)

	f.write('| Name | Value | Details |  \n')
	f.write('| ---- | ----- | ------- |  \n')

	for value in enum['values']:
		f.write('| `%s` | `%s` | %s  \n' % (value['name'],
			value['value'].replace('|', '\\|'), value['brief']))

	page_footer(f, module)

def output_home_and_sidebar(root):
	fs = open('_Sidebar.md', 'w')

	# Static pages
	fs.write('#### Info  \n')
	fs.write('- [Building](Building)  \n')
	fs.write('- [Contributing](Contributing)  \n')
	fs.write('- [Generic Objects](Generic-Objects)  \n')

	fs.write('#### [Modules](Home)  \n')

	# Home
	fsh = open('Home.md', 'w')
	fsh.write('| Module | Description |  \n')
	fsh.write('| ------ | ----------- |  \n')

	for module in sorted(root.keys()):
		fs.write('- [%s](%s)  \n' % (module, module))
		fsh.write('| [%s](%s) | %s |  \n' % (module, module, root[module]['mbrief']))

def output_pages(root, links):
	for module, info in root.items():
		f = open('doc/%s.md' % module, 'w')

		if info.get('mbrief'):
			f.write('%s  \n\n' % info['mbrief'])

		if info.get('mdetails'):
			f.write('%s  \n\n' % info['mdetails'])

		if info.get('functions'):
			f.write('### Functions  \n')
			f.write('| Name | Brief |  \n')
			f.write('| ---- | ----- |  \n')
			for func in info['functions']:
				output_func(links, module, func)
				f.write('| [%s](%s) | %s |  \n' % (func['name'], func['name'], func.get('brief', 'The brief goes here.')))

		if info.get('structs'):
			f.write('### Structures  \n')
			f.write('| Name | Brief |  \n')
			f.write('| ---- | ----- |  \n')
			for struct in info['structs']:
				output_struct(links, module, struct)
				f.write('| [%s](%s) | %s |  \n' % (struct['name'], struct['name'], struct.get('brief', 'The brief goes here.')))

		if info.get('enums'):
			f.write('### Enumerations  \n')
			f.write('| Name | Brief |  \n')
			f.write('| ---- | ----- |  \n')
			for enum in info['enums']:
				output_enum(module, enum)
				f.write('| [%s](%s) | %s |  \n' % (enum['name'], enum['name'], enum.get('brief', 'The brief goes here.')))

		if info.get('function_typedefs'):
			f.write('### Function Typedefs  \n')
			f.write('| Name | Brief |  \n')
			f.write('| ---- | ----- |  \n')
			for ftype in info['function_typedefs']:
				output_func(links, module, ftype, fptrs=True)
				f.write('| [%s](%s) | %s |  \n' % (ftype['name'], ftype['name'], ftype.get('brief', 'The brief goes here.')))

		if info.get('typedefs'):
			f.write('### Basic Typedefs  \n')
			f.write('| Name | Type |  \n')
			f.write('| ---- | ---- |  \n')
			for btype in info['typedefs']:
				f.write('| `%s` | `%s` |  \n' % (btype[0], btype[1]))

		if info.get('defines'):
			f.write('### Literals  \n')
			f.write('| Name | Value | Details |  \n')
			f.write('| ---- | ----- | ------- |  \n')
			for define in info['defines']:
				f.write('| `%s` | `%s` | %s |  \n' % (define['name'], define['value'], define['brief']))


# Parsing

lines = get_lines()
lines = squish_line_doc(lines)

root = get_modules(lines)
lines = get_contexts(root, lines)
lines = get_enums(root, lines)
lines = get_funcs(root, lines)
lines = get_structs(root, lines)
lines = get_funcs(root, lines, fptrs=True)
lines = get_typedefs(root, lines)
lines = get_constants(root, lines)


# JSON interface file (clean)

open('matoya.json', 'w').write(json.dumps(root, indent=4))


# Wikify interface file

links = make_links(root)
wikify(root, links)


# Wiki output

for f in os.listdir('doc'):
    os.remove(os.path.join('doc', f))

output_home_and_sidebar(root)
output_pages(root, links)
