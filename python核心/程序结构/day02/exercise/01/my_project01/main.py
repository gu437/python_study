import skill_system.skill_manager

m = skill_system.skill_manager.Man()

m.man_01()


"""
当前代码执行的结果是
func03
func02
func01
但是这很奇怪逻辑上来讲应该是
func01
func02
func03
怎么颠倒了

因为导入过程中有一个事件发生就是，被导入的模块首先执行一遍其中的全部代码，也就是我们导入skill_system.skill_manager
时先执行一遍skill_manager中的全部代码，而skill_manager中的首个代码又是导入skill_system.skill_deployer那就继续
执行skill_deployer中的全部代码（注意此时skill_manager中后续的代码并未执行因为先执行的导入所以直接跳转到别的模块中了）
最终到达list_helper而list_helper中并没有导入模块所以直接执行了全部的语句也就是打印func03此时list_helper执行完毕，再回退到上一个
跳转过来的模块也就是skill_deployer然后执行了后续的打印func02,让你然后到skill_manager打印func01然后再执行此时的main中的后续语句
但是这里又有一个特点就是"如果一个模块已经导入，则再次导入时不会重新执行模块内的语句。"，因此只执行一遍且是颠倒的
"""