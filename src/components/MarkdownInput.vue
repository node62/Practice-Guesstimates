<template>
  <div class="markdown-input-container">
    <div 
      v-if="!isEditing && modelValue" 
      class="markdown-preview"
      :class="textareaClass"
      @click="startEditing"
    >
      <pre><code class="hljs" :class="defaultLanguage" v-html="highlightedCode"></code></pre>
    </div>
    <textarea 
      v-else
      ref="textareaRef"
      :class="textareaClass"
      :placeholder="placeholder"
      :value="modelValue"
      @input="onInput"
      @blur="stopEditing"
    ></textarea>
  </div>
</template>

<script setup>
import { ref, computed, nextTick, watch } from 'vue'
import hljs from 'highlight.js'
import 'highlight.js/styles/atom-one-dark.css'

const props = defineProps({
  modelValue: String,
  placeholder: String,
  textareaClass: String,
  defaultLanguage: {
    type: String,
    default: 'sql'
  }
})

const emit = defineEmits(['update:modelValue', 'blur', 'input'])

const isEditing = ref(false)
const textareaRef = ref(null)

const highlightedCode = computed(() => {
  if (!props.modelValue) return ''
  try {
    return hljs.highlight(props.modelValue, { language: props.defaultLanguage }).value
  } catch (e) {
    // Fallback if language isn't loaded or error
    return hljs.highlightAuto(props.modelValue).value
  }
})

const startEditing = async () => {
  isEditing.value = true
  await nextTick()
  if (textareaRef.value) {
    textareaRef.value.focus()
    resize()
  }
}

const stopEditing = () => {
  isEditing.value = false
  emit('blur')
}

const onInput = (e) => {
  emit('update:modelValue', e.target.value)
  emit('input', e)
  resize()
}

const resize = () => {
  if (textareaRef.value) {
    textareaRef.value.style.height = 'auto'
    textareaRef.value.style.height = textareaRef.value.scrollHeight + 'px'
  }
}

watch(() => props.modelValue, () => {
  if (isEditing.value) {
    nextTick(resize)
  }
}, { immediate: true })

defineExpose({
  resize
})
</script>

<style scoped>
.markdown-input-container {
  width: 100%;
  display: flex;
}

.markdown-preview {
  cursor: text;
  padding: 0 !important;
}

.markdown-preview pre {
  margin: 0;
  padding: 0.5rem;
  border-radius: 4px;
  background-color: transparent;
  overflow-x: auto;
  white-space: pre-wrap;
}

.markdown-preview code {
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 0.85em;
  background: transparent;
  white-space: pre-wrap;
}
</style>
