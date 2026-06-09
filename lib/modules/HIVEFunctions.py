"""
This is my attempt at a TDFunctions style global module. It can be called
via op.MOD.mod.HF, or if it lives in local/modules, simply mod.HF 
and is meant to house generic functions I find myself coming back to again and again
"""

from collections import OrderedDict
from tokenize import ContStr
import TDJSON
import os 
import subprocess
import TDFunctions as TDF
from datetime import datetime
log = op.LOGGER

@property
def NumberTypes():
	return ['Float', 'Int', 'RGB', 'RGBA', 'XY', 'XYZ', 'UV', 'UVW', 'WH' ]



#	parameter methods

def ParSet(Op, Print=False, Debug=False, **kwargs):
	"""
	Generic kwargs setter for an arbitrary number of parameters.
	Print will log the arguments, Debug will log missing parameters
	"""
	if Print: print(Op, Debug, kwargs)
	for arg, val in kwargs.items():
		try:
			Op.par[arg] = val
		except:
			if Debug: debug(f'{arg} parameter not found in {Op}')
			pass
			
def ParGet(Op, *args):
	"""
	ParGet uses kwargs as a generic par getter returning a list of ordered dict items. 
	If 'Print' or 'Debug' are amongst the arguments, the textport will log it
	"""
	Print = 'Print' in args
	Debug = 'Debug' in args
	parDict = {}#OrderedDict()
	#if Print: print(tuple(arg for arg in args if arg not in ['Print', 'Debug', 'print', 'debug']))
	for arg in args:
		if arg not in ['Print', 'Debug', 'print', 'debug']:
			try:
				parDict[arg] = Op.par[arg].eval()
			except:
				if Debug: debug(f'{arg} parameter not found in {Op}')
				pass
	if Print: print(parDict)
	if Debug: debug(parDict)
	return parDict#list(parDict.items())

def Open(Op, Print=False, Debug=False, **kwargs):
	"""
	Opens the target Op's viewer, calling ParSet to arbitrarily set target Op's parameters
	if Print: log kwargs
	if Debug: debug missing parameters
	kwargs can be any parameters of the target Op	
	"""
	ParSet(Op, Print, Debug, **kwargs)
	Op.openViewer()


def OpenParameters(Op):
	"""use PARPOPUP component to open a floating viewer if you've got it"""
	try:
		op.PARPOPUP.Open(Op= Op.path, 
						Label=Op.name, 
						Header=False, 
						Height=750,
						Width=600,
						Pagenames = True,
						Builtin = True,
						Viewer=True)
	except:
		Op.openParameters()

def DestroyPages(comp, pages=None):
	"""Destroy customPar pages based on stringName. if no list of pages is specified, all customPages will be destroyed"""
	pageList = [customPage.name for customPage in comp.customPages]
	if pages == None:
		pages = pageList
	for p in reversed(pages):
		if p in pageList:
			n = pageList.index(p)
			comp.customPages[n].destroy()
			debug(f'customPage: {p} destroyed from op: {comp}')		
	
def SetParMode(targetOp, pageScope: list=None, parScope: list =None, mode='constant'):
	"""Change the par mode for a list of pages and or parameters"""
	lookup = {
		'constant'		: ParMode.CONSTANT,
		'CONSTANT'		: ParMode.CONSTANT,
		'expression'	: ParMode.EXPRESSION,
		'expr'			: ParMode.EXPRESSION,
		'EXPRESSION'	: ParMode.EXPRESSION,
		'bind'			: ParMode.BIND,
		'BIND'			: ParMode.BIND
	}
	mode = lookup[mode]
	pageList = [customPage.name for customPage in targetOp.customPages]
	parList = targetOp.customPars
	if pageScope == None or pageScope == '*':	pageScope = pageList
	if parScope == None or parScope == '*':	parScope = parList
	for p in parList:
		if p.page in pageScope:
			if p.page in pageList:
				if p.name in [p.name for p in parScope]:
					try:
						op(targetOp).par[p.name].mode = mode
						debug()
					except Exception as e:
						debug(e)
						#debug(f"SetParMode to {mode }failed for {op(targetOp)}[{p.name}]")


def CopyPars(fromOp, toOp, pageScope: list=None, parScope: list =None, builtin=False, default=False, expression=False, reference=False, bind=False, dataRef=False, bindRef=False, dataBind=False, bindParent=False, expr2const = False, readOnly=False):
	"""
	Copy customPars from one COMP to another, or a list of other ops. a list of pages and or parameters 
	can be specified, and a number of flags can be set to bind or reference pars from the 
	target op to the receiving op, or to its parent
	"""
	if type(toOp) is not list:
		toOps = [toOp]
	else: toOps = toOp
	for toOp in toOps:
		if builtin:
			parList = fromOp.builtinPars
			pageList = [page.name for page in fromOp.pages]
		else:
			pageList = [customPage.name for customPage in fromOp.customPages]
			parList = fromOp.customPars
		if pageScope == None or pageScope == '*':	pageScope = pageList
		if parScope == None or parScope == '*':	parScope = [p.name for p in parList]
		for p in parList:
			if p.page in pageScope:
				if p.page in pageList:
					if p.name in parScope:
						if builtin:
							if expression:
								for par in p.tuplet:
									op(toOp).par[par.name].val = op(fromOp).par[par.name].val
									op(toOp).par[par.name].expr = op(fromOp).par[par.name].expr	
									op(toOp).par[par.name].mode = op(fromOp).par[par.name].mode						
						else:

							try:
								jsonDict = TDJSON.parameterToJSONPar(p, extraAttrs=['val', 'readOnly', 'help'], forceAttrLists=False)
								TDJSON.addParameterFromJSONDict(toOp, jsonDict, replace=True, setValues=False, ignoreAttrErrors=True, fixParNames=True)						
								if bind:
									try:
										for par in p.tuplet:
											try:
												if par.isMenu and par.menuSource != '':
													toOp.par[par.name].menuSource= f"op('./{fromOp.name}').par['{par.name}']"
												op(toOp).par[par.name].bindExpr =TDF.getShortcutPath(toOp, fromOp, toParName=par.name)
											except Exception as e:
												debug(e)
											# if par.isMenu and par.menuSource != '':
											# 	if isinstance(par, par.menuSource.eval()):
										# 		op(toOp).par[par.name].menuSource = f"op('{fromOp}').{op(fromOp).par[par.name].menuSource}"
									except:
										continue
								else:		
									if bindRef:
										for par in p.tuplet:
											op(fromOp).par[par.name].bindExpr = TDF.getShortcutPath(fromOp, toOp, toParName=par.name)
									elif bindParent:
										for par in p.tuplet:
											op(fromOp).par[par.name].bindExpr = f"parent().par['{par.name}']"
									elif expression:
										for par in p.tuplet:
											op(toOp).par[par.name].val = op(fromOp).par[par.name].val
											op(toOp).par[par.name].expr = op(fromOp).par[par.name].expr	
											op(toOp).par[par.name].mode = op(fromOp).par[par.name].mode		
									elif reference:
										for par in p.tuplet:
											op(toOp).par[par.name].expr = f"op('{fromOp}').par['{par.name}']"					
									elif dataRef:
										for par in p.tuplet:
											op(fromOp).par[par.name].expr = f"op('null_data')['{par.name}']"	
									elif dataBind:
										for par in p.tuplet:
											op(fromOp).par[par.name].bindExpr = f"op('bind_data')['{par.name}']"	
								
								for par in p.tuplet:
									op(toOp).par[par.name].readOnly = readOnly
								for par in p.tuplet:
									op(toOp).par[par.name] = op(fromOp).par[par.name].val

							except Exception as e:
								debug(e)
								pass




def COMPSting(fromOp, toOp, pageScope = None, parScope=None, bind=False, dataRef = False):
	pageList = [customPage.name for customPage in fromOp.customPages]
	parList = fromOp.customPars
	if pageScope == None or pageScope == '*':	pageScope = pageList
	
	if fromOp.parent() != toOp:
		new = toOp.copy(fromOp)
	#	debug(new)
	else: new = fromOp
	CopyPars(fromOp=new, toOp=toOp, pageScope=pageScope, parScope=parScope, bind=bind, dataRef = dataRef)
	fromExtsLen = fromOp.par.extension1.sequence.numBlocks
	extList = [toOp.par[f"extension{r}"] for r in range(1, toOp.par.extension1.sequence.numBlocks)]
	if fromExtsLen == 1 and fromOp.par.extension1 == "":
		debug("empty")
		pass
	elif fromExtsLen == 1 and fromOp.par.extension1 != "":
		r = 1
		toExtsLen = toOp.par.extension1.sequence.numBlocks
		extObj = new.par[f"extension{r}"].val
		extScript = f"op('{toOp}').par.extension{toExtsLen + r} = \"op('./{new.name}').{extObj}\""
		nameScript = f"op('{toOp}').par.extname{toExtsLen + r} = op('{new}').par.extname{r}"
		promoteScript = f"op('{toOp}').par.promoteextension{toExtsLen + r} = \"op('{new}').par.promoteextension{r}\""
		if new.par.extension1 not in extList:
			run(extScript)
			#debug(extScript)
			run(nameScript)
			#debug(nameScript)
			run(promoteScript, delayFrames=1)
			#debug(promoteScript)
	elif fromExtsLen > 1:
		debug(f"greater than 1 {fromExtsLen}")
		for r in range(1, fromExtsLen):
			if new.par[f"extension{r}"] not in extList:
				toExtsLen = toOp.par.extension1.sequence.numBlocks
				debug(toExtsLen)
				extObj = fromOp.par[f"extension{r}"].val
				debug(extObj)
				extScript = f"op('{toOp}').par.extension{toExtsLen + r} = \"op('./{new.name}').{extObj}\""
				nameScript = f"op('{toOp}').par.extname{toExtsLen + r} = op('{new}').par.extname{r}"
				promoteScript = f"op('{toOp}').par.promoteextension{toExtsLen + r} = op('{new}').par.promoteextension{r}"
				run(extScript)
				run(nameScript)
				run(promoteScript)
	log.Info(f"HF COMPSting({fromOp}, {toOp})")

def AppendExtensions(fromOp, toOp):
	"""Method for copying the extension references from one COMP to another. kind of hacky, I had some edge cases that wanted this"""
	fromExtsLen = fromOp.par.extension1.sequence.numBlocks
	extList = [toOp.par[f"extension{r}"] for r in range(1, toOp.par.extension1.sequence.numBlocks)]
	if fromExtsLen == 1 and fromOp.par.extension1 == "":
		debug("empty")
		pass
	elif fromExtsLen == 1 and fromOp.par.extension1 != "":
		r = 1
		toExtsLen = toOp.par.extension1.sequence.numBlocks
		extObj = new.par[f"extension{r}"].val
		extScript = f"op('{toOp}').par.extension{toExtsLen + r} = \"op('./{new.name}').{extObj}\""
		nameScript = f"op('{toOp}').par.extname{toExtsLen + r} = op('{new}').par.extname{r}"
		promoteScript = f"op('{toOp}').par.promoteextension{toExtsLen + r} = \"op('{new}').par.promoteextension{r}\""
		if new.par.extension1 not in extList:
			run(extScript)
			#debug(extScript)
			run(nameScript)
			#debug(nameScript)
			run(promoteScript, delayFrames=1)
			#debug(promoteScript)
	elif fromExtsLen > 1:
		debug(f"greater than 1 {fromExtsLen}")
		for r in range(1, fromExtsLen):
			if new.par[f"extension{r}"] not in extList:
				toExtsLen = toOp.par.extension1.sequence.numBlocks
				debug(toExtsLen)
				extObj = fromOp.par[f"extension{r}"].val
				debug(extObj)
				extScript = f"op('{toOp}').par.extension{toExtsLen + r} = \"op('./{new.name}').{extObj}\""
				nameScript = f"op('{toOp}').par.extname{toExtsLen + r} = op('{new}').par.extname{r}"
				promoteScript = f"op('{toOp}').par.promoteextension{toExtsLen + r} = op('{new}').par.promoteextension{r}"
				run(extScript, delayFrames = r*10)
				run(nameScript, delayFrames = r*11)
				run(promoteScript, delayFrames = r*12)
	log.Info(f"HF AppendExtensions({fromOp}, {toOp})")

def Customize(comp):
	"""open CustomPar dialog editor for argued operator. if the OP is not a COMP, it will instead customize the parent"""
	if not comp.isCOMP:
		comp = comp.parent()
	op.TDDialogs.op('CompEditor').EditComp(comp)

def SetDefaultFromValue(comp, pageScope: list=None, parScope: list =None):
	"""
	set the specified operator's parameters' or pages of parameters' defaults 
	from their current values
	"""
	pageList = [customPage.name for customPage in comp.customPages]
	parList = comp.customPars
	if pageScope == None or pageScope == '*':	pageScope = pageList
	if parScope == None or parScope == '*':	parScope = parList
	for p in parList:
		if p.page in pageScope:
			if p.page in pageList:
				if p.name in [p.name for p in parScope]:
					try:
						p.default = p.val
						log.Debug("f update {p.owner}['{p.name}']: {p.val}, {p.normMin}, {p.normMax}, {p.style}")
						if p.style in ['Float', 'Int', 'RGB', 'RGBA', 'XY', 'XYZ', 'UV', 'UVW', 'WH' ]:
							if p.val >= p.normMax:
								p.normMax = p.val
							if p.val <= p.normMin:
								p.normMin = p.val		
					except Exception as e:
						debug(e)
#						print(f"SetDefaultFromValues() failed for {comp}['{p.name}']")



def OpenNetwork(comp, showParameters=True, inside=False, floating=True):
	"""helper method to open a floating or inherited network at the supplied comp position"""
	if floating:
		pane = TDF.showInPane(comp, inside=inside)
		pane.showParameters = showParameters
	else:
		ui.panes[0].owner = comp



def Explorer(path):
	ui.viewFile(path, showInFolder=True)

	### DEPRECATED method replaced by ui.viewFile(URL_or_path, showInFolder=True) in late 2022 build of TD
	# FILEBROWSER_PATH = os.path.join(os.getenv('WINDIR'), 'explorer.exe')
	# path = os.path.normpath(path)
	# #debug(FILEBROWSER_PATH)
	# if os.path.isdir(path):
	# 	subprocess.run([FILEBROWSER_PATH, path])
	# elif os.path.isfile(path):
	# 	subprocess.run([FILEBROWSER_PATH, '/select,', path]) 
	# log.Info(f"HIVEFunctions Explorer() | {path}")


def DocstringsToHelp(targetOp):
	"""
	hacky method for writing extension docstrings to customPar alt.rollover help attribute for par passthrough customPars
	"""
	for p in targetOp.customPars:
		help = p.help	
		if hasattr(targetOp, p.name):
			debug(hasattr(targetOp, p.name))
			docstring = f"op('{targetOp.path}').{p.name}.__doc__"
			if len(targetOp.extensions) > 0:		
				if p.help and p.help!= 'Help not available.':
					help += f"; __docs__:  {eval(docstring)}"
				else:
					help = eval(docstring)
				if help != None and help != '':		
					try:
						debug(help)
						targetOp.par[p.name].help = help
						debug(f"parameter {p} help attribute updated with {help}")
					except Exception as e:
						help = ''
				
# sting functionality
def CollapseSting(targetComp):
	"""sting target Op with a Header per customPage named expand for UberGUI"""
	Op = targetComp
	pageList = [p for p in Op.customPages]
	for n in pageList:
		legalName = tdu.legalName(n.name)
		legalName = legalName.replace('_', '')
		n.name = legalName
	newPageList = [p for p in Op.customPages]
	for n in newPageList:
		pName = n.name
		pCap = pName.capitalize() + 'expand'
		label = pName + '>'
		page = Op.appendCustomPage(pName)
		newTuplet = page.appendHeader(pCap, label=label, order=-1)

def Test(string='Test'):
	debug(string)


def Timestamp(format="%Y.%m.%d.%H.%M.%S%f"):
	now = datetime.now()
	current_time = now.strftime(format)
	return current_time	

def AddAboutPage(COMP, drmbt=False):
	newPage = COMP.appendCustomPage('About')
	version = newPage.appendStr('Version')
	commitdate = newPage.appendStr('Commitdate', label='Commit Date')
	contact = newPage.appendStr('Contact')
	instagramurl = newPage.appendStr('Instagramurl', label='Instagram URL')
	giturl = newPage.appendStr('Giturl', label= 'Git URL')
	supporturl = newPage.appendStr('Supporturl', label='Support URL')
	helpurl = newPage.appendStr('Helpurl', label='Help URL')
	
	git = newPage.appendPulse('Git')
	support = newPage.appendPulse('Support')
	help = newPage.appendPulse('Help')
	readme = newPage.appendPulse('Readme')

	AboutSting(COMP)
	ReadmeSting(COMP)

	if drmbt==True:
		COMP.par.Version = '1.0'
		COMP.par.Version.readOnly = True
		COMP.par.Commitdate= Timestamp('%Y.%m.%d')
		COMP.par.Commitdate.readOnly = True
		COMP.par.Contact = 'Vincent@drmbt.com'
		COMP.par.Contact.readOnly = True
		COMP.par.Instagramurl = 'instagram.com/drmbt'
		COMP.par.Instagramurl.readOnly = True
		COMP.par.Giturl = 'github.com/drmbt'
		COMP.par.Supporturl = 'https://drmbt.com/projects/about/'
		COMP.par.Supporturl.readOnly = True

def AboutSting(path):
	target = op(path)
#	debug(target.findChildren(depth=1, name='AboutExt'))
	if target.findChildren(depth=1, name='AboutExt') == []:

		aSting = target.copy(op('AboutExt'))
		aSting.nodeX = TDF.findNetworkEdges(target)['positions']['left'] -150
		aSting.nodeY = 150
		aExec = target.copy(op('extensionParExecHelp'))
		aExec.nodeX = TDF.findNetworkEdges(target)['positions']['left'] -150
		aExec.nodeY = 150

		extsLen = target.par.extension1.sequence.numBlocks
		if target.par.extension1.eval() =='' and extsLen == 1:
			extNum = 1
			target.par.extension1.sequence.numBlocks = extsLen + 1
		else:
			extNum = extsLen + 1
			target.par.extension1.sequence.numBlocks = extsLen + 2
		
		ext1Script = f"op('{target}').par.extension{extNum} = \"op('./AboutExt').module.AboutExt(me)\""
		name1Script = f"op('{target}').par.extname{extNum} = 'AboutExt'"
		promote1Script = f"op('{target}').par.promoteextension{extNum} = True"


		run(ext1Script)
		run(name1Script)
		run(promote1Script)

def ReadmeSting(COMPpath):
	target = op(COMPpath)
	if not target.op('readme'):
		readme = target.create(textDAT, 'readme')
		readme.nodeX = TDF.findNetworkEdges(target)['positions']['left'] -150
		readme.nodeY = 150
		readme.text = f'"""\nreadme for {target.name}\n"""'

def LogdebugSting(COMPpath):
	"""add Logdebug parameter to debug page of supplied path"""
	if not hasattr(op(COMPpath).par, 'Logdebug'):
		try:
			sting = op(COMPpath).appendCustomPage('Debug').appendToggle('Logdebug')
			op(COMPpath).par.Logdebug.default = True
			op(COMPpath).par.Logdebug.help = 'Enable LOGGER messages'
			log.Debug(f"HIVEFunctions | LogdebugSting({COMPpath})")
		except:
			log.Error(f"HIVEFunctions | FAILED: LogdebugSting({COMPpath})")


def Vscript(string='Test Vscript', fromOP=''):
	if fromOP =='': fromOP = parent()
	mod.VscriptExt.VscriptExt.ParseString(fromOP, string)
	return string  





_task_dict = {}

def Lag(caller_id, input_value, lag_up=.2, lag_down=.2):
	global _task_dict
	debug(input_value)
	if caller_id not in _task_dict:
		_task_dict[caller_id] = {
			'prev': None,
			'target': None,
			'lag_up': lag_up,
			'lag_down': lag_down
		}
	task = _task_dict[caller_id]
	if task['target'] is None:
		task['target'] = input_value
		task['prev'] = input_value
		return input_value
	
	else:
		
		task['target'] = input_value
		debug(task['target'], input_value)
		task['lag_up']= lag_up
		task['lag_down']= lag_down
		delta = (task['target'] - task['prev']) / (max(task['lag_up'], task['lag_down']) * project.cookRate)
		if input_value > task['target']:
			smoothed_value = task['prev'] + delta / max(1, task['lag_up'] * project.cookRate)
		else:
			smoothed_value = task['prev'] + delta / max(1, task['lag_down'] * project.cookRate)
		if (task['target'] - task['prev']) * (input_value - task['prev']) <= 0:
			smoothed_value = input_value
		task['prev'] = smoothed_value
		task['target'] = input_value
	return smoothed_value


_filter_task_dict = {}

def Filter(caller_id, input_value, time):
	'''
	oneline expression that replicates functionality of Filter chop
	and can be called from multiple locations
	'''
	global _filter_task_dict
	if caller_id not in _filter_task_dict:
		_filter_task_dict[caller_id] = {
			'prev': None,
			'target': None,
			'time' : time
		}
	task = _filter_task_dict[caller_id]
	if task['target'] is None:
		task['target'] = input_value
		task['prev'] = input_value
		return input_value
	else:
		task['target'] = input_value
		task['time']= time
		
		delta = (task['target'] - task['prev']) / (task['time'] * project.cookRate)
		smoothed_value = task['prev'] + delta
		if abs(smoothed_value - task['target']) < abs(delta):
			smoothed_value = task['target']
		task['prev'] = smoothed_value		
		return smoothed_value

