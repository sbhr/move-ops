import streamlit as st
import json
import os
from uuid import uuid4

DATA_FILE = os.path.join(os.path.dirname(__file__), 'tasks.json')
CATEGORIES = ['役所の手続き', '公共料金', '荷造り', '住所変更']

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data.get('tasks', [])

def save_tasks(tasks):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump({'tasks': tasks}, f, ensure_ascii=False, indent=2)

def add_task(category, title, description):
    tasks = load_tasks()
    new_task = {
        'id': str(uuid4()),
        'category': category,
        'title': title,
        'description': description,
        'completed': False
    }
    tasks.append(new_task)
    save_tasks(tasks)

def update_task(task_id, title, description):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['title'] = title
            task['description'] = description
            break
    save_tasks(tasks)

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t['id'] != task_id]
    save_tasks(tasks)

def toggle_complete(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            break
    save_tasks(tasks)

def main():
    st.title('引越しタスク管理ツール')
    st.sidebar.header('カテゴリ選択')
    category = st.sidebar.selectbox('カテゴリー', CATEGORIES)
    tasks = [t for t in load_tasks() if t['category'] == category]
    st.header(f'カテゴリ: {category}')

    # タスク追加
    with st.expander('タスクを追加'):
        with st.form('add_task_form', clear_on_submit=True):
            title = st.text_input('タイトル')
            description = st.text_area('詳細')
            submitted = st.form_submit_button('追加')
            if submitted and title:
                add_task(category, title, description)
                st.success('タスクを追加しました')
                st.rerun()

    # タスク一覧
    st.subheader('未完了タスク')
    for task in [t for t in tasks if not t['completed']]:
        with st.container():
            cols = st.columns([6, 2, 1, 1])
            cols[0].markdown(f"**{task['title']}**\n{task['description']}")
            if cols[1].button('完了', key='done_'+task['id']):
                toggle_complete(task['id'])
                st.rerun()
            if cols[2].button('編集', key='edit_'+task['id']):
                with st.form('edit_'+task['id']):
                    new_title = st.text_input('タイトル', value=task['title'])
                    new_desc = st.text_area('詳細', value=task['description'])
                    if st.form_submit_button('保存'):
                        update_task(task['id'], new_title, new_desc)
                        st.success('タスクを更新しました')
                        st.rerun()
            if cols[3].button('削除', key='del_'+task['id']):
                delete_task(task['id'])
                st.warning('タスクを削除しました')
                st.rerun()

    st.subheader('完了済みタスク')
    for task in [t for t in tasks if t['completed']]:
        with st.container():
            cols = st.columns([6, 2, 1, 1])
            cols[0].markdown(f"~~{task['title']}~~\n{task['description']}")
            if cols[1].button('未完了に戻す', key='undone_'+task['id']):
                toggle_complete(task['id'])
                st.rerun()
            if cols[2].button('編集', key='edit_done_'+task['id']):
                with st.form('edit_done_'+task['id']):
                    new_title = st.text_input('タイトル', value=task['title'])
                    new_desc = st.text_area('詳細', value=task['description'])
                    if st.form_submit_button('保存'):
                        update_task(task['id'], new_title, new_desc)
                        st.success('タスクを更新しました')
                        st.rerun()
            if cols[3].button('削除', key='del_done_'+task['id']):
                delete_task(task['id'])
                st.warning('タスクを削除しました')
                st.rerun()

if __name__ == '__main__':
    main()
