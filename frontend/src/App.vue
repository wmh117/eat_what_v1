<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const foodName = ref('');
const category = ref('');
const location = ref('');
const isRolling = ref(false);
const selectedLocation = ref('');
const allFoods = ref(['黄焖鸡', '麻辣烫', '螺蛳粉', '煎饼果子', '刀削面', '水饺', '炒饭', '火锅']);
const locations = ['西苑', '东苑', '北苑'];

const fetchAllFoods = async () => {
  try {
    let url = '/foods/';
    if (selectedLocation.value) {
      url += `?location=${selectedLocation.value}`;
    }
    const response = await axios.get(url);
    if (response.data.length > 0) {
      allFoods.value = response.data.map(f => f.name);
    }
  } catch (error) {
    console.error('获取美食列表失败:', error);
  }
};

const fetchRandomFood = async () => {
  if (isRolling.value) return;
  
  isRolling.value = true;
  let i = 0;
  
  const rollTimer = setInterval(() => {
    foodName.value = allFoods.value[i % allFoods.value.length];
    i++;
  }, 60);
  
  try {
    let url = '/foods/random-food';
    const params = [];
    
    params.push(`category=正餐`);
    
    if (selectedLocation.value) {
      params.push(`location=${selectedLocation.value}`);
    }
    
    url += '?' + params.join('&');
    
    const [response] = await Promise.all([
      axios.get(url),
      new Promise(resolve => setTimeout(resolve, 1500))
    ]);
    
    clearInterval(rollTimer);
    isRolling.value = false;
    foodName.value = response.data.name;
    category.value = response.data.category;
    location.value = response.data.location;
  } catch (error) {
    clearInterval(rollTimer);
    isRolling.value = false;
    foodName.value = '连接后端失败';
    category.value = '';
    location.value = '';
    console.error(error);
  }
};

const selectLocation = (loc) => {
  selectedLocation.value = selectedLocation.value === loc ? '' : loc;
};

onMounted(() => {
  fetchAllFoods();
});
</script>

<template>
  <div class="card">
    <h1>🍱 今天吃什么？</h1>
    
    <div class="filter-section">
      <div class="filter-group">
        <span class="filter-label">选择食堂</span>
        <div class="filter-tags">
          <button 
            v-for="loc in locations" 
            :key="loc"
            :class="['filter-tag', { active: selectedLocation === loc }]"
            @click="selectLocation(loc)"
          >
            {{ loc }}
          </button>
        </div>
        <span v-if="!selectedLocation" class="filter-hint">（未选择则随机地点）</span>
      </div>
    </div>

    <div class="food-container">
      <div :class="['food-name', { 'rolling': isRolling, 'selected': !isRolling && foodName }]">
        {{ foodName || '点击开始' }}
      </div>
      <div v-if="category && !isRolling" class="info-tags">
        <span class="tag location-tag">{{ location }}</span>
      </div>
    </div>

    <button @click="fetchRandomFood" :disabled="isRolling">
      {{ isRolling ? '正在挑选...' : '开始抽取' }}
    </button>

    <div v-if="!isRolling && foodName && foodName !== '连接后端失败'" class="message">
      这顿去【{{ location }}】吃【{{ foodName }}】！
    </div>
  </div>
</template>

<style scoped>
.card {
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(20px);
  padding: 48px 32px;
  border-radius: 32px;
  box-shadow: 
    0 10px 25px rgba(0, 0, 0, 0.08),
    0 4px 15px rgba(0, 0, 0, 0.05),
    inset 0 1px 0 rgba(255, 255, 255, 0.8);
  text-align: center;
  width: 380px;
  border: 1px solid rgba(255, 255, 255, 0.3);
}

h1 {
  font-size: 1.5rem;
  color: #1d1d1f;
  font-weight: 600;
  margin-bottom: 24px;
  letter-spacing: -0.3px;
}

.current-time-hint {
  font-size: 0.8125rem;
  color: #86868b;
  margin-bottom: 20px;
  padding: 8px 14px;
  background: rgba(0, 0, 0, 0.05);
  border-radius: 16px;
  display: inline-block;
}

.time-value {
  font-weight: 600;
  color: #1d1d1f;
}

.auto-hint {
  color: #86868b;
  margin-left: 6px;
}

.filter-section {
  margin-bottom: 24px;
}

.filter-group {
  margin-bottom: 12px;
}

.filter-label {
  font-size: 0.75rem;
  color: #86868b;
  margin-right: 8px;
  font-weight: 500;
}

.filter-tags {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  justify-content: center;
}

.filter-tag {
  padding: 8px 18px;
  border-radius: 20px;
  border: 1px solid #d2d2d7;
  background: white;
  color: #1d1d1f;
  font-size: 0.8125rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
}

.filter-tag:hover {
  border-color: #007aff;
  background: rgba(0, 122, 255, 0.1);
  transform: scale(1.02);
}

.filter-tag.active {
  background: #007aff;
  border-color: #007aff;
  color: white;
}

.filter-hint {
  font-size: 0.75rem;
  color: #86868b;
  display: block;
  margin-top: 8px;
}

.food-container {
  height: 180px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  margin-bottom: 24px;
  background: linear-gradient(145deg, #fafafa, #f5f5f7);
  border-radius: 20px;
  position: relative;
  overflow: hidden;
}

.food-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: -50%;
  width: 200%;
  height: 100%;
  background: linear-gradient(90deg, 
    transparent 0%, 
    rgba(255, 255, 255, 0.6) 50%, 
    transparent 100%);
  animation: shimmer 3s infinite;
}

@keyframes shimmer {
  0% { transform: translateX(-50%); }
  100% { transform: translateX(50%); }
}

.food-name {
  font-size: 2.5rem;
  font-weight: 700;
  color: #1d1d1f;
  letter-spacing: -1px;
  z-index: 1;
}

.info-tags {
  display: flex;
  gap: 8px;
  margin-top: 16px;
  z-index: 1;
}

.tag {
  font-size: 0.75rem;
  padding: 5px 12px;
  border-radius: 16px;
  font-weight: 500;
}

.category-tag {
  background: #f5f5f7;
  color: #1d1d1f;
}

.location-tag {
  background: #007aff;
  color: white;
}

.rolling {
  animation: roll-move 0.1s infinite;
  opacity: 0.7;
}

@keyframes roll-move {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-3px); }
}

.selected {
  animation: bounce-in 0.5s cubic-bezier(0.34, 1.56, 0.64, 1);
}

@keyframes bounce-in {
  0% { 
    transform: scale(0.8); 
    opacity: 0; 
  }
  50% { 
    transform: scale(1.05); 
  }
  100% { 
    transform: scale(1); 
    opacity: 1; 
  }
}

button {
  background: #1d1d1f;
  color: white;
  border: none;
  padding: 15px 32px;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 16px;
  cursor: pointer;
  width: 100%;
  transition: all 0.2s ease;
}

button:hover:not(:disabled) {
  background: #3d3d3d;
}

button:active:not(:disabled) {
  transform: scale(0.98);
}

button:disabled {
  background: #c7c7cc;
  cursor: not-allowed;
}

.message {
  margin-top: 20px;
  font-size: 0.875rem;
  color: #86868b;
  line-height: 1.5;
}
</style>
