<template>
  <div class="flex h-screen w-screen bg-[#F0F4F8] overflow-hidden font-sans text-slate-800">
    <!-- Sidebar Lateral -->
    <aside class="w-24 bg-[#0A192F] text-slate-300 flex flex-col items-center py-6 justify-between select-none shrink-0">
      <div class="flex flex-col items-center gap-8 w-full">
        <!-- Logo Icon -->
        <div class="w-12 h-12 bg-indigo-600 rounded-xl flex items-center justify-center shadow-lg shadow-indigo-500/20 text-white font-bold text-xl">
          PC
        </div>
        
        <!-- Navigation Links -->
        <nav class="flex flex-col gap-6 w-full px-2">
          <button 
            v-for="item in menuItems" 
            :key="item.id"
            @click="activeMenu = item.id"
            :class="[
              activeMenu === item.id 
                ? 'bg-indigo-650/40 text-white border-l-4 border-indigo-500' 
                : 'hover:bg-slate-800/50 text-slate-400 hover:text-slate-200',
              'flex flex-col items-center py-3 rounded-lg transition-all duration-150 cursor-pointer w-full text-center'
            ]"
          >
            <component :is="item.icon" class="h-6 w-6 mb-1" />
            <span class="text-[10px] font-bold tracking-wider uppercase">{{ item.label }}</span>
          </button>
        </nav>
      </div>
      
      <!-- Footer Version -->
      <div class="text-[10px] text-slate-500 font-bold">
        v1.0.0
      </div>
    </aside>

    <!-- Conteúdo Principal -->
    <div class="flex-1 flex flex-col h-full overflow-hidden">
      
      <!-- Topbar Header -->
      <header class="bg-white px-8 py-5 border-b border-slate-200 flex flex-col md:flex-row justify-between items-start md:items-center gap-6 shrink-0 shadow-sm">
        <div class="flex items-center gap-4">
          <div class="w-1.5 h-10 bg-indigo-600 rounded-full"></div>
          <div>
            <h1 class="text-xl md:text-2xl font-extrabold text-slate-800 uppercase tracking-tight leading-none">
              Monitoramento de Leitos
            </h1>
            <p class="text-xs md:text-sm text-slate-500 font-semibold mt-1 uppercase tracking-wider">
              Para Coorte Microbiológico
            </p>
          </div>
        </div>

        <!-- Filtros Rápidos (Linha 1) -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 w-full md:w-auto max-w-2xl">
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Unidade Funcional</label>
            <select v-model="filtroUnidade" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-600 cursor-pointer text-slate-700 min-w-[140px]">
              <option value="Todos">Todos</option>
              <option value="Neonatologia">Neonatologia</option>
              <option value="UTI Adulto">UTI Adulto</option>
            </select>
          </div>
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Tipo de Precaução</label>
            <select v-model="filtroPrecaucao" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px]">
              <option value="Todos">Todos</option>
              <option value="P. PADRÃO">P. PADRÃO</option>
              <option value="P. CONTATO">P. CONTATO</option>
              <option value="P. CONTATO/AEROSSOL">P. CONTATO/AEROSSOL</option>
            </select>
          </div>
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Perfil de Resistência</label>
            <select v-model="filtroResistencia" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-2 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px]">
              <option value="Todos">Todos</option>
              <option value="Burkholderia">Burkholderia</option>
              <option value="Pseudomonas">Pseudomonas</option>
            </select>
          </div>
        </div>
      </header>

      <!-- Sub-filtros e Card de Métricas -->
      <section class="bg-white/80 backdrop-blur px-8 py-3 border-b border-slate-200 flex flex-wrap justify-between items-center gap-4 shrink-0 select-none">
        <!-- Filtros Secundários (Linha 2) -->
        <div class="flex flex-wrap items-center gap-4">
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Sexo</label>
            <select v-model="filtroSexo" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[100px]">
              <option value="Todos">Todos</option>
              <option value="M">Masculino</option>
              <option value="F">Feminino</option>
            </select>
          </div>
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Especialidade</label>
            <select v-model="filtroEspecialidade" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[130px]">
              <option value="Todos">Todos</option>
              <option value="NEONATOLOGIA">Neonatologia</option>
            </select>
          </div>
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Paciente Regulado?</label>
            <select v-model="filtroRegulado" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[120px]">
              <option value="Todos">Todos</option>
              <option value="Sim">Sim</option>
              <option value="Não">Não</option>
            </select>
          </div>
        </div>

        <!-- Grande Card de Pacientes em Precaução -->
        <div class="flex items-center gap-4 bg-gradient-to-r from-blue-50 to-indigo-50 border border-indigo-100 rounded-2xl px-6 py-2.5 shadow-sm">
          <div class="text-right">
            <span class="text-[11px] font-bold text-slate-500 uppercase tracking-wider block">Pacientes em Precaução</span>
            <span class="text-2xl font-black text-indigo-900">{{ resumo?.total_precaucao || 28 }}</span>
          </div>
          <!-- Biohazard / Shield Icon -->
          <div class="w-10 h-10 bg-indigo-650 text-white rounded-xl flex items-center justify-center shadow-md">
            <svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
            </svg>
          </div>
        </div>
      </section>

      <!-- Tabela / Lista de Leitos -->
      <main class="flex-1 overflow-auto px-8 py-6">
        <div v-if="loading" class="h-full flex flex-col justify-center items-center gap-3">
          <div class="animate-spin rounded-full h-10 w-10 border-4 border-indigo-600 border-t-transparent"></div>
          <span class="text-xs font-bold text-slate-500 uppercase tracking-widest">Carregando Leitos...</span>
        </div>

        <div v-else class="bg-white rounded-3xl border border-slate-100 shadow-sm overflow-hidden">
          <table class="min-w-full divide-y divide-slate-150">
            <thead class="bg-[#1E3A8A] text-white">
              <tr>
                <th class="px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Quarto</th>
                <th class="px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Nome/Situação</th>
                <th class="px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Prontuário</th>
                <th class="px-3 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Sexo</th>
                <th class="px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Especialidade</th>
                <th class="px-4 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Pacientes Regulados</th>
                <th class="px-4 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Data de Internação</th>
                <th class="px-4 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Tempo de Permanência</th>
                <th class="px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Perfil de Resistência</th>
                <th class="px-5 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Tipo de Precaução</th>
                <th class="px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Observação</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 bg-white">
              <tr 
                v-for="l in leitosFiltrados" 
                :key="l.quarto"
                :class="[
                  l.nome_situacao === 'DESOCUPADO' 
                    ? 'bg-slate-50/60 text-slate-400 italic' 
                    : 'hover:bg-slate-50/40 text-slate-700 transition-colors duration-100'
                ]"
              >
                <!-- Quarto -->
                <td class="px-4 py-3 whitespace-nowrap text-xs font-black tracking-tight">{{ l.quarto }}</td>
                
                <!-- Nome / Situação -->
                <td class="px-6 py-3 text-xs font-bold whitespace-nowrap">
                  <span :class="l.nome_situacao === 'DESOCUPADO' ? 'text-slate-400' : 'text-slate-800'">
                    {{ l.nome_situacao }}
                  </span>
                </td>
                
                <!-- Prontuário -->
                <td class="px-4 py-3 whitespace-nowrap text-xs font-semibold">{{ l.prontuario || '--' }}</td>
                
                <!-- Sexo -->
                <td class="px-3 py-3 whitespace-nowrap text-center text-xs font-bold">{{ l.sexo || '--' }}</td>
                
                <!-- Especialidade -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-medium">{{ l.especialidade || '--' }}</td>
                
                <!-- Pacientes Regulados -->
                <td class="px-4 py-3 whitespace-nowrap text-center text-xs">{{ l.regulados || '--' }}</td>
                
                <!-- Data de Internação -->
                <td class="px-4 py-3 whitespace-nowrap text-center text-xs font-semibold">{{ l.data_internacao || '--' }}</td>
                
                <!-- Tempo de Permanência -->
                <td class="px-4 py-3 whitespace-nowrap text-center text-xs font-bold">
                  {{ l.tempo_permanencia !== null ? l.tempo_permanencia : '--' }}
                </td>
                
                <!-- Perfil de Resistência -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-bold text-red-650">{{ l.perfil_resistencia || '--' }}</td>
                
                <!-- Tipo de Precaução -->
                <td class="px-5 py-3 whitespace-nowrap text-center text-xs font-black">
                  <span 
                    v-if="l.tipo_precaucao" 
                    :class="getBadgeClass(l.tipo_precaucao)"
                  >
                    {{ l.tipo_precaucao }}
                  </span>
                  <span v-else>--</span>
                </td>
                
                <!-- Observação -->
                <td class="px-6 py-3 text-xs font-medium max-w-sm overflow-hidden text-ellipsis">{{ l.observacao || '--' }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </main>

      <!-- Footer Rodapé -->
      <footer class="bg-white border-t border-slate-200 px-8 py-4 flex flex-col md:flex-row justify-between items-center gap-4 shrink-0 shadow-inner select-none">
        
        <!-- Última Atualização -->
        <div class="flex items-center gap-2 text-xs font-bold text-slate-500 uppercase">
          <svg class="h-4 w-4 text-slate-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          Última Atualização: {{ resumo?.ultima_atualizacao || '--' }}
        </div>

        <!-- Métricas Rápidas do Rodapé -->
        <div class="flex flex-wrap items-center gap-3">
          <div class="flex items-center gap-2 border border-slate-150 rounded-xl px-4 py-1.5 bg-slate-50/50">
            <span class="text-[10px] font-extrabold text-slate-400 uppercase tracking-wide">Contato</span>
            <span class="text-xs font-black text-indigo-750">{{ resumo?.contato || '--' }}</span>
          </div>
          <div class="flex items-center gap-2 border border-slate-150 rounded-xl px-4 py-1.5 bg-slate-50/50">
            <span class="text-[10px] font-extrabold text-slate-400 uppercase tracking-wide">Gotículas</span>
            <span class="text-xs font-black text-indigo-750">{{ resumo?.goticulas || '--' }}</span>
          </div>
          <div class="flex items-center gap-2 border border-slate-150 rounded-xl px-4 py-1.5 bg-slate-50/50">
            <span class="text-[10px] font-extrabold text-slate-400 uppercase tracking-wide">Contato/Aerossol</span>
            <span class="text-xs font-black text-indigo-750">{{ resumo?.contato_aerossol || '--' }}</span>
          </div>
          <div class="flex items-center gap-2 border border-slate-150 rounded-xl px-4 py-1.5 bg-slate-50/50">
            <span class="text-[10px] font-extrabold text-slate-400 uppercase tracking-wide">Contato/Gotículas</span>
            <span class="text-xs font-black text-indigo-750">{{ resumo?.contato_goticulas || '--' }}</span>
          </div>
        </div>

        <!-- Ação Atualizar e Logos -->
        <div class="flex items-center gap-4">
          <button 
            @click="carregarDados" 
            class="flex items-center gap-2 bg-[#009688] hover:bg-[#00796B] text-white font-bold px-5 py-2 rounded-xl text-xs transition duration-150 shadow-sm cursor-pointer uppercase tracking-wider"
          >
            <svg class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 1121.21 8H18.25" />
            </svg>
            Atualizar
          </button>
          
          <!-- Mock logos -->
          <div class="flex items-center gap-2 border-l border-slate-200 pl-4 h-6 text-slate-400 text-xs font-black tracking-widest">
            HC-UFPE / EBSERH
          </div>
        </div>
      </footer>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed, h } from 'vue';
import axios from 'axios';

// Sidebar Menu Items
const activeMenu = ref('geral');
const menuItems = ref([
  {
    id: 'indice',
    label: 'Índice',
    icon: {
      render: () => h('svg', { class: 'h-6 w-6', fill: 'none', viewBox: '0 0 24 24', stroke: 'currentColor' }, [
        h('path', { 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-width': '2', d: 'M4 6h16M4 12h16M4 18h7' })
      ])
    }
  },
  {
    id: 'geral',
    label: 'Geral',
    icon: {
      render: () => h('svg', { class: 'h-6 w-6', fill: 'none', viewBox: '0 0 24 24', stroke: 'currentColor' }, [
        h('path', { 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-width': '2', d: 'M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z' })
      ])
    }
  },
  {
    id: 'exames',
    label: 'Exames',
    icon: {
      render: () => h('svg', { class: 'h-6 w-6', fill: 'none', viewBox: '0 0 24 24', stroke: 'currentColor' }, [
        h('path', { 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-width': '2', d: 'M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z' })
      ])
    }
  },
  {
    id: 'status',
    label: 'Status',
    icon: {
      render: () => h('svg', { class: 'h-6 w-6', fill: 'none', viewBox: '0 0 24 24', stroke: 'currentColor' }, [
        h('path', { 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-width': '2', d: 'M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z' })
      ])
    }
  }
]);

// Filters State
const filtroUnidade = ref('Todos');
const filtroPrecaucao = ref('Todos');
const filtroResistencia = ref('Todos');
const filtroSexo = ref('Todos');
const filtroEspecialidade = ref('Todos');
const filtroRegulado = ref('Todos');

// Core Data
const leitos = ref<any[]>([]);
const resumo = ref<any>(null);
const loading = ref(false);

// Load Data Function
const carregarDados = async () => {
  loading.value = true;
  try {
    const res = await axios.get('/api/leitos');
    leitos.value = res.data.leitos;
    resumo.value = res.data.resumo;
  } catch (err) {
    console.error('Falha ao carregar leitos:', err);
  } finally {
    loading.value = false;
  }
};

// Filtered Leitos computed property
const leitosFiltrados = computed(() => {
  return leitos.value.filter(l => {
    // Se estiver desocupado, não aplica filtros de paciente
    if (l.nome_situacao === 'DESOCUPADO') {
      return true;
    }
    
    // Filtrar por unidade (Mock simplificado apenas)
    if (filtroUnidade.value !== 'Todos' && filtroUnidade.value.toLowerCase() !== 'neonatologia') {
      return false;
    }
    
    // Filtro Precaução
    if (filtroPrecaucao.value !== 'Todos') {
      if (!l.tipo_precaucao || !l.tipo_precaucao.toUpperCase().includes(filtroPrecaucao.value.toUpperCase())) {
        return false;
      }
    }
    
    // Filtro Resistência
    if (filtroResistencia.value !== 'Todos') {
      if (!l.perfil_resistencia || !l.perfil_resistencia.toUpperCase().includes(filtroResistencia.value.toUpperCase())) {
        return false;
      }
    }

    // Filtro Sexo
    if (filtroSexo.value !== 'Todos') {
      if (l.sexo !== filtroSexo.value) {
        return false;
      }
    }

    // Filtro Especialidade
    if (filtroEspecialidade.value !== 'Todos') {
      if (l.especialidade !== filtroEspecialidade.value) {
        return false;
      }
    }

    // Filtro Regulado
    if (filtroRegulado.value !== 'Todos') {
      const regulado = l.regulados ? 'Sim' : 'Não';
      if (regulado !== filtroRegulado.value) {
        return false;
      }
    }
    
    return true;
  });
});

// Color badge for each Precaution type
const getBadgeClass = (tipo: string) => {
  const t = tipo.toUpperCase();
  if (t.includes('CONTATO/AEROSSOL') || t.includes('AEROSSOL/CONTATO')) {
    return 'px-2.5 py-1 rounded-lg text-[10px] font-black bg-rose-100 text-rose-800 border border-rose-200 uppercase';
  }
  if (t.includes('CONTATO')) {
    return 'px-2.5 py-1 rounded-lg text-[10px] font-black bg-blue-100 text-blue-800 border border-blue-200 uppercase';
  }
  if (t.includes('GOTÍCULAS') || t.includes('GOTICULAS')) {
    return 'px-2.5 py-1 rounded-lg text-[10px] font-black bg-amber-100 text-amber-800 border border-amber-200 uppercase';
  }
  return 'px-2.5 py-1 rounded-lg text-[10px] font-black bg-slate-100 text-slate-700 border border-slate-200 uppercase';
};

onMounted(() => {
  carregarDados();
});
</script>
