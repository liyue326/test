<script setup>
import { ref, onMounted } from "vue";

const API = "/api";

const items = ref([]);
const loading = ref(false);
const error = ref("");

const formTitle = ref("");
const formDesc = ref("");
const editingId = ref(null);

async function fetchItems() {
  loading.value = true;
  error.value = "";
  try {
    const res = await fetch(`${API}/items`);
    if (!res.ok) throw new Error(await res.text());
    items.value = await res.json();
  } catch (e) {
    error.value = "加载失败：请确认后端已启动（端口 8000）且数据库可用。";
    items.value = [];
  } finally {
    loading.value = false;
  }
}

async function submitCreate() {
  if (!formTitle.value.trim()) return;
  error.value = "";
  const res = await fetch(`${API}/items`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: formTitle.value.trim(),
      description: formDesc.value.trim() || null,
    }),
  });
  if (!res.ok) {
    error.value = "创建失败";
    return;
  }
  formTitle.value = "";
  formDesc.value = "";
  await fetchItems();
}

function startEdit(item) {
  editingId.value = item.id;
  formTitle.value = item.title;
  formDesc.value = item.description || "";
}

function cancelEdit() {
  editingId.value = null;
  formTitle.value = "";
  formDesc.value = "";
}

async function submitUpdate() {
  if (!editingId.value || !formTitle.value.trim()) return;
  error.value = "";
  const res = await fetch(`${API}/items/${editingId.value}`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: formTitle.value.trim(),
      description: formDesc.value.trim() || null,
    }),
  });
  if (!res.ok) {
    error.value = "更新失败";
    return;
  }
  cancelEdit();
  await fetchItems();
}

async function removeItem(id) {
  if (!confirm("确定删除这条记录？")) return;
  error.value = "";
  const res = await fetch(`${API}/items/${id}`, { method: "DELETE" });
  if (!res.ok && res.status !== 204) {
    error.value = "删除失败";
    return;
  }
  if (editingId.value === id) cancelEdit();
  await fetchItems();
}

onMounted(fetchItems);
</script>

<template>
  <div>
    <h1>条目管理</h1>

    <div v-if="error" class="err">{{ error }}</div>

    <div class="card">
      <template v-if="editingId === null">
        <div class="row">
          <div style="flex: 1; min-width: 140px">
            <label for="title">标题</label>
            <input id="title" v-model="formTitle" placeholder="必填" />
          </div>
        </div>
        <div class="row">
          <div style="flex: 1">
            <label for="desc">描述</label>
            <textarea id="desc" v-model="formDesc" placeholder="可选" />
          </div>
        </div>
        <div class="row">
          <button
            type="button"
            class="btn btn-primary"
            :disabled="loading || !formTitle.trim()"
            @click="submitCreate"
          >
            新增
          </button>
        </div>
      </template>
      <template v-else>
        <p style="margin: 0 0 0.75rem; font-size: 0.875rem; color: #8b98a5">
          编辑 #{{ editingId }}
        </p>
        <div class="row">
          <div style="flex: 1; min-width: 140px">
            <label for="etitle">标题</label>
            <input id="etitle" v-model="formTitle" />
          </div>
        </div>
        <div class="row">
          <div style="flex: 1">
            <label for="edesc">描述</label>
            <textarea id="edesc" v-model="formDesc" />
          </div>
        </div>
        <div class="row">
          <button
            type="button"
            class="btn btn-primary"
            :disabled="loading || !formTitle.trim()"
            @click="submitUpdate"
          >
            保存
          </button>
          <button type="button" class="btn btn-ghost" @click="cancelEdit">
            取消
          </button>
        </div>
      </template>
    </div>

    <div class="card">
      <p v-if="loading" style="margin: 0; color: #8b98a5">加载中…</p>
      <ul v-else-if="items.length" class="list">
        <li v-for="item in items" :key="item.id" class="item-row">
          <div class="item-body">
            <strong>{{ item.title }}</strong>
            <p v-if="item.description">{{ item.description }}</p>
          </div>
          <div class="item-actions">
            <button
              type="button"
              class="btn btn-ghost"
              :disabled="editingId !== null"
              @click="startEdit(item)"
            >
              编辑
            </button>
            <button
              type="button"
              class="btn btn-danger"
              :disabled="editingId !== null"
              @click="removeItem(item.id)"
            >
              删除
            </button>
          </div>
        </li>
      </ul>
      <p v-else class="empty">暂无数据，请在上方新增一条。</p>
    </div>
  </div>
</template>
