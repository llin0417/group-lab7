# 食谱收藏管理 - B 修改注释，制造合并冲突

recipe_list = []
recycle_bin = []

def add_recipe(name):
    recipe_list.append(name)
    print(f"✅ 成功添加食谱：{name}")

def delete_to_recycle(name):
    """删除食谱，移入回收站"""
    if name in recipe_list:
        recipe_list.remove(name)
        recycle_bin.append(name)
        print(f"🗑️ 食谱 {name} 移入回收站")
    else:
        print("❌ 找不到这个食谱")

def restore_recipe(name):
    """从回收站恢复"""
    if name in recycle_bin:
        recycle_bin.remove(name)
        recipe_list.append(name)
        print(f"🔄 恢复食谱：{name}")
    else:
        print("❌ 回收站没有该食谱")

def permanent_delete(name):
    """永久销毁"""
    if name in recycle_bin:
        recycle_bin.remove(name)
        print(f"☠️ 永久删除食谱：{name}")
    else:
        print("❌ 回收站没有该食谱")

def show_all():
    print("\n--- 当前食谱列表 ---")
    print(recipe_list)
    print("\n--- 回收站 ---")
    print(recycle_bin)

# 测试
if __name__ == "__main__":
    add_recipe("番茄炒蛋")
    show_all()
    delete_to_recycle("番茄炒蛋")
    show_all()
    restore_recipe("番茄炒蛋")
    show_all()
