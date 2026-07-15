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
      <header class="bg-white px-8 py-4 border-b border-slate-200 flex flex-col md:flex-row justify-between items-start md:items-center gap-6 shrink-0 shadow-sm">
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

        <!-- Bloco EXAMES Centralizado (Conforme imagem de referência) -->
        <div v-if="activeMenu === 'exames'" class="bg-[#5C7E9C] text-white px-12 py-2.5 rounded shadow-sm text-center font-extrabold tracking-widest text-2xl uppercase">
          Exames
        </div>

        <!-- Bloco STATUS Centralizado (Conforme imagem de referência) -->
        <div v-if="activeMenu === 'status'" class="bg-[#5A7E9C] text-white px-10 py-2 rounded shadow-sm text-center font-extrabold tracking-widest text-2xl uppercase flex items-center justify-between gap-12">
          <span>Status</span>
          <div class="flex items-center gap-2 select-none text-left shrink-0">
            <div class="flex flex-col">
              <label class="text-[9px] font-bold text-slate-200 uppercase tracking-wider mb-0.5">Unidade Funcional</label>
              <select v-model="filtroStatusUnidade" class="bg-white/10 border border-white/20 rounded px-2 py-0.5 text-xs font-semibold focus:outline-none cursor-pointer text-white min-w-[120px]">
                <option value="Todos" class="text-slate-800">Todos</option>
                <option value="11º NORTE" class="text-slate-800">11º NORTE</option>
              </select>
            </div>
          </div>
        </div>

        <!-- Bloco RELATÓRIO Centralizado -->
        <div v-if="activeMenu === 'relatorio'" class="bg-[#5C7E9C] text-white px-12 py-2.5 rounded shadow-sm text-center font-extrabold tracking-widest text-2xl uppercase">
          Relatórios
        </div>

        <!-- Logo Vigilância no Canto Superior Direito -->
        <div class="shrink-0">
          <img :src="logoVigilancia" alt="Vigilância Microbiológica" class="h-16 md:h-20 w-auto object-contain" />
        </div>
      </header>

      <!-- Sub-filtros e Card de Métricas (Geral) -->
      <section v-if="activeMenu === 'geral'" class="bg-white/80 backdrop-blur px-8 py-3 border-b border-slate-200 flex flex-wrap justify-between items-center gap-4 shrink-0 select-none">
        <!-- Filtros Secundários (Linha 2) -->
        <div class="flex flex-wrap items-center gap-4">
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Unidade Funcional</label>
            <select v-model="filtroUnidade" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-600 cursor-pointer text-slate-700 min-w-[140px]">
              <option value="Todos">Todos</option>
              <option value="Neonatologia">Neonatologia</option>
              <option value="UTI Adulto">UTI Adulto</option>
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
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Sexo</label>
            <select v-model="filtroSexo" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[100px]">
              <option value="Todos">Todos</option>
              <option value="M">Masculino</option>
              <option value="F">Feminino</option>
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
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Tipo de Precaução</label>
            <select v-model="filtroPrecaucao" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px]">
              <option value="Todos">Todos</option>
              <option value="P. PADRÃO">P. PADRÃO</option>
              <option value="P. CONTATO">P. CONTATO</option>
              <option value="P. CONTATO/AEROSSOL">P. CONTATO/AEROSSOL</option>
            </select>
          </div>
          <div class="flex flex-col">
            <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Perfil de Resistência</label>
            <select v-model="filtroResistencia" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px]">
              <option value="Todos">Todos</option>
              <option value="Burkholderia">Burkholderia</option>
              <option value="Pseudomonas">Pseudomonas</option>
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

      <!-- Filtros para Exames -->
      <section v-else-if="activeMenu === 'exames'" class="bg-white/80 backdrop-blur px-8 py-3 border-b border-slate-200 shrink-0 select-none">
        <div class="flex flex-wrap items-center gap-4 justify-between">
          <div class="flex flex-wrap items-center gap-4">
            <!-- Solicitação -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Solicitação</label>
              <div class="flex items-center bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 h-[34px] min-w-[140px]">
                <input v-model="filtroExameSolicitacao" type="text" placeholder="Inserir Solicitação" class="bg-transparent border-none text-xs font-semibold focus:outline-none text-slate-700 w-full" />
                <button class="text-slate-400 hover:text-slate-650 cursor-pointer">
                  <svg class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14 5l7 7m0 0l-7 7m7-7H3" />
                  </svg>
                </button>
              </div>
            </div>

            <!-- Paciente -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Paciente</label>
              <div class="flex items-center bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 h-[34px] min-w-[160px]">
                <input v-model="filtroExamePaciente" type="text" placeholder="Inserir Paciente" class="bg-transparent border-none text-xs font-semibold focus:outline-none text-slate-700 w-full" />
                <button class="text-slate-400 hover:text-slate-650 cursor-pointer">
                  <svg class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
                  </svg>
                </button>
              </div>
            </div>

            <!-- Unidade Solicitante -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Unidade Solicitante</label>
              <select v-model="filtroExameUnidade" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                <option value="Todos">Todos</option>
                <option value="10º NORTE">10º NORTE</option>
              </select>
            </div>

            <!-- Data Solicitação -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Data Solicitação</label>
              <div class="flex items-center gap-1">
                <input v-model="filtroExameDataSolicitacaoInicio" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                <span class="text-slate-400 text-xs">até</span>
                <input v-model="filtroExameDataSolicitacaoFim" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
              </div>
            </div>

            <!-- Data Liberação -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Data Liberação</label>
              <div class="flex items-center gap-1">
                <input v-model="filtroExameDataLiberacaoInicio" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                <span class="text-slate-400 text-xs">até</span>
                <input v-model="filtroExameDataLiberacaoFim" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
              </div>
            </div>

            <!-- Microrganismo -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Microrganismo</label>
              <select v-model="filtroExameMicrorganismo" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                <option value="Todos">Todos</option>
              </select>
            </div>

            <!-- Perfil de Resistência -->
            <div class="flex flex-col">
              <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1">Perfil de Resistência</label>
              <select v-model="filtroExameResistencia" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                <option value="Todos">Todos</option>
              </select>
            </div>
          </div>
        </div>
      </section>

      <!-- Tabela / Lista de Leitos ou Exames -->
      <main class="flex-1 overflow-hidden flex flex-col px-8 py-6">
        <div v-if="loading || loadingExames" class="h-full flex flex-col justify-center items-center gap-3">
          <div class="animate-spin rounded-full h-10 w-10 border-4 border-indigo-600 border-t-transparent"></div>
          <span class="text-xs font-bold text-slate-500 uppercase tracking-widest">Carregando Dados...</span>
        </div>

        <!-- Se for Geral (Leitos) -->
        <div v-else-if="activeMenu === 'geral'" class="bg-white rounded-3xl border border-slate-100 shadow-sm overflow-y-auto flex-1">
          <table class="min-w-full border-separate border-spacing-0 divide-y divide-slate-150">
            <thead class="text-white">
              <tr>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Quarto</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Nome/Situação</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Prontuário</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-3 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Sexo</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Especialidade</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Pacientes Regulados</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Data de Internação</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Tempo de Permanência</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Perfil de Resistência</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-5 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Tipo de Precaução</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Observação</th>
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

        <!-- Se for Exames -->
        <div v-else-if="activeMenu === 'exames'" class="bg-white rounded-3xl border border-slate-100 shadow-sm overflow-y-auto flex-1">
          <table class="min-w-full border-separate border-spacing-0 divide-y divide-slate-150">
            <thead class="text-white">
              <tr>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Prontuário</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Paciente</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Unidade Solicitante</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Solicitação</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Data Solicitação</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Data Liberação</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Exame Solicitado</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Material Análise</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Microrganismo</th>
                <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Perfil de Resistência</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100 bg-white">
              <tr 
                v-for="e in examesFiltrados" 
                :key="e.solicitacao + '-' + e.data_liberacao"
                class="hover:bg-slate-50/40 text-slate-700 transition-colors duration-100"
              >
                <!-- Prontuário -->
                <td class="px-4 py-3 whitespace-nowrap text-xs font-semibold">{{ e.prontuario }}</td>
                <!-- Paciente -->
                <td class="px-6 py-3 text-xs font-bold whitespace-nowrap text-slate-800">{{ e.paciente }}</td>
                <!-- Unidade Solicitante -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-medium">{{ e.unidade_solicitante }}</td>
                <!-- Solicitação -->
                <td class="px-4 py-3 whitespace-nowrap text-xs font-semibold">{{ e.solicitacao }}</td>
                <!-- Data Solicitação -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-semibold">{{ e.data_solicitacao }}</td>
                <!-- Data Liberação -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-semibold">{{ e.data_liberacao }}</td>
                <!-- Exame Solicitado -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-bold text-slate-700">{{ e.exame_solicitado }}</td>
                <!-- Material Análise -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-medium">{{ e.material_analise }}</td>
                <!-- Microrganismo -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-semibold text-slate-500">{{ e.microrganismo || '--' }}</td>
                <!-- Perfil de Resistência -->
                <td class="px-6 py-3 whitespace-nowrap text-xs font-semibold text-slate-500">{{ e.perfil_resistencia || '--' }}</td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Se for Status -->
        <div v-else-if="activeMenu === 'status'" class="flex-1 overflow-hidden flex flex-col lg:flex-row gap-6">
          <!-- Lado Esquerdo (Gauges e Tabela) -->
          <div class="flex flex-col gap-6 w-full lg:w-[420px] shrink-0 overflow-hidden">
            <!-- Gauges -->
            <div class="bg-white rounded-3xl border border-slate-100 p-6 shadow-sm flex justify-around items-center gap-4 select-none shrink-0">
              <div class="flex flex-col items-center gap-2">
                <span class="text-[10px] font-extrabold text-slate-500 uppercase tracking-wider text-center">Taxa de ocupação Global</span>
                <div class="relative w-28 h-28 flex items-center justify-center">
                  <svg class="w-full h-full transform -rotate-90">
                    <circle cx="56" cy="56" r="46" stroke="#E2E8F0" stroke-width="10" fill="transparent" />
                    <circle cx="56" cy="56" r="46" stroke="#10B981" stroke-width="10" fill="transparent" stroke-linecap="round" :stroke-dasharray="289" :stroke-dashoffset="289 - (289 * 78.01) / 100" />
                  </svg>
                  <span class="absolute text-lg font-black text-slate-800">78.01%</span>
                </div>
              </div>

              <div class="flex flex-col items-center gap-2">
                <span class="text-[10px] font-extrabold text-slate-500 uppercase tracking-wider text-center">Taxa de ocupação operacional</span>
                <div class="relative w-28 h-28 flex items-center justify-center">
                  <svg class="w-full h-full transform -rotate-90">
                    <circle cx="56" cy="56" r="46" stroke="#E2E8F0" stroke-width="10" fill="transparent" />
                    <circle cx="56" cy="56" r="46" stroke="#10B981" stroke-width="10" fill="transparent" stroke-linecap="round" :stroke-dasharray="289" :stroke-dashoffset="289 - (289 * 79.37) / 100" />
                  </svg>
                  <span class="absolute text-lg font-black text-slate-800">79.37%</span>
                </div>
              </div>
            </div>

            <!-- Tabela Lateral Enfermaria / Leito / Prontuário -->
            <div class="bg-white rounded-3xl border border-slate-100 shadow-sm overflow-y-auto flex-1 flex flex-col">
              <table class="min-w-full border-separate border-spacing-0 divide-y divide-slate-150">
                <thead class="text-white">
                  <tr>
                    <th class="sticky top-0 z-10 bg-[#0A192F] px-4 py-3 text-left text-xs font-bold uppercase tracking-wider">Enfermaria</th>
                    <th class="sticky top-0 z-10 bg-[#0A192F] px-4 py-3 text-left text-xs font-bold uppercase tracking-wider">Leito</th>
                    <th class="sticky top-0 z-10 bg-[#0A192F] px-4 py-3 text-left text-xs font-bold uppercase tracking-wider">Prontuário</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100 bg-white">
                  <tr v-for="item in leitosStatusFiltrados" :key="item.leito" class="hover:bg-slate-50/40 text-slate-700 transition-colors duration-100">
                    <td class="px-4 py-3.5 whitespace-nowrap text-xs font-semibold">{{ item.enfermaria }}</td>
                    <td class="px-4 py-3.5 whitespace-nowrap text-xs font-black">{{ item.leito }}</td>
                    <td class="px-4 py-3.5 whitespace-nowrap text-xs font-semibold">{{ item.prontuario }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>

          <!-- Lado Direito (Métricas e Gráfico de Distribuição) -->
          <div class="flex-1 flex flex-col gap-6 overflow-hidden">
            <!-- Cards de Métricas -->
            <div class="grid grid-cols-2 xl:grid-cols-4 gap-4 select-none shrink-0">
              <!-- Pacientes -->
              <div class="bg-white border border-slate-100 rounded-3xl p-5 shadow-sm flex flex-col items-center justify-center">
                <span class="text-[10px] font-bold text-slate-500 uppercase tracking-wider text-center">Pacientes</span>
                <span class="text-3xl font-black text-indigo-900 mt-1">{{ dataStatus?.metricas?.pacientes || 227 }}</span>
              </div>
              <!-- Leitos Cadastrados -->
              <div class="bg-white border border-slate-100 rounded-3xl p-5 shadow-sm flex flex-col items-center justify-center">
                <span class="text-[10px] font-bold text-slate-500 uppercase tracking-wider text-center">Leitos Cadastrados</span>
                <span class="text-3xl font-black text-indigo-900 mt-1">{{ dataStatus?.metricas?.leitos_cadastrados || 291 }}</span>
              </div>
              <!-- Leitos Operacionais -->
              <div class="bg-white border border-slate-100 rounded-3xl p-5 shadow-sm flex flex-col items-center justify-center">
                <span class="text-[10px] font-bold text-slate-500 uppercase tracking-wider text-center">Leitos Operacionais</span>
                <span class="text-3xl font-black text-indigo-900 mt-1">{{ dataStatus?.metricas?.leitos_operacionais || 283 }}</span>
              </div>
              <!-- Leitos Extras -->
              <div class="bg-white border border-slate-100 rounded-3xl p-5 shadow-sm flex flex-col items-center justify-center">
                <span class="text-[10px] font-bold text-slate-500 uppercase tracking-wider text-center">Leitos Extras</span>
                <span class="text-3xl font-black text-indigo-900 mt-1">{{ dataStatus?.metricas?.leitos_extras || 5 }}</span>
              </div>
            </div>

            <!-- Gráfico de Donut e Legenda -->
            <div class="bg-white rounded-3xl border border-slate-100 p-6 shadow-sm flex-1 flex flex-col md:flex-row items-center gap-6 justify-around overflow-y-auto">
              <!-- Legenda de Status -->
              <div class="flex flex-col gap-2 min-w-[220px]">
                <div v-for="item in dataStatus?.distribuicao_status" :key="item.status" class="flex items-center gap-2">
                  <span class="w-3.5 h-3.5 rounded-full shrink-0" :style="{ backgroundColor: item.cor }"></span>
                  <span class="text-[10px] font-bold text-slate-500 uppercase tracking-wider">{{ item.status }}</span>
                  <span class="text-xs font-black text-slate-800 ml-auto">{{ item.quantidade }}</span>
                </div>
              </div>

              <!-- Gráfico de Rosca (Donut Chart SVG) -->
              <div class="relative w-64 h-64 flex flex-col items-center justify-center select-none shrink-0">
                <h3 class="text-center text-[11px] font-extrabold text-indigo-950 uppercase tracking-wider mb-2">
                  Distribuição de Leitos por Status
                </h3>
                <div class="relative w-48 h-48 flex items-center justify-center">
                  <svg class="w-full h-full transform -rotate-90">
                    <!-- Ocupado: 227 (78%) -->
                    <circle cx="96" cy="96" r="72" stroke="#1E90FF" stroke-width="20" fill="transparent" :stroke-dasharray="452" :stroke-dashoffset="0" />
                    <!-- Desocupado: 40 (13.7%) -->
                    <circle cx="96" cy="96" r="72" stroke="#000080" stroke-width="20" fill="transparent" :stroke-dasharray="452" :stroke-dashoffset="452 * 0.78" />
                    <!-- Precaução Contato: 11 (3.7%) -->
                    <circle cx="96" cy="96" r="72" stroke="#FF4500" stroke-width="20" fill="transparent" :stroke-dasharray="452" :stroke-dashoffset="452 * (0.78 + 0.137)" />
                    <!-- Sobras / Outros: 13 (4.6%) -->
                    <circle cx="96" cy="96" r="72" stroke="#800080" stroke-width="20" fill="transparent" :stroke-dasharray="452" :stroke-dashoffset="452 * (0.78 + 0.137 + 0.037)" />
                  </svg>
                  <div class="absolute flex flex-col items-center justify-center bg-white rounded-full w-32 h-32 border border-slate-100 shadow-inner">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Total</span>
                    <span class="text-2xl font-black text-indigo-950">291</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Se for Relatório -->
        <div v-else-if="activeMenu === 'relatorio'" class="flex-1 overflow-hidden flex flex-col gap-6 print:p-0 print:bg-white print:overflow-visible">
          <!-- Filtros para Relatórios (Semelhante a exames + borracha) -->
          <section class="bg-white/80 backdrop-blur px-6 py-3 border border-slate-200 rounded-3xl shrink-0 select-none print:hidden shadow-sm">
            <div class="flex flex-col gap-4">
              <!-- Primeira Linha de Filtros -->
              <div class="flex flex-wrap items-end gap-4 justify-between">
                <div class="flex flex-wrap items-center gap-4">
                  <!-- Prontuário -->
                  <div class="flex flex-col">
                    <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                      Prontuário
                      <button @click="resetFiltro('prontuario')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                        <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </label>
                    <div class="flex items-center bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 h-[34px] min-w-[120px]">
                      <input v-model="filtroRelatorioProntuario" type="text" placeholder="Inserir Prontuário" class="bg-transparent border-none text-xs font-semibold focus:outline-none text-slate-700 w-full" />
                    </div>
                  </div>

                  <!-- Paciente -->
                  <div class="flex flex-col">
                    <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                      Paciente
                      <button @click="resetFiltro('paciente')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                        <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </label>
                    <div class="flex items-center bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 h-[34px] min-w-[150px]">
                      <input v-model="filtroRelatorioPaciente" type="text" placeholder="Inserir Paciente" class="bg-transparent border-none text-xs font-semibold focus:outline-none text-slate-700 w-full" />
                    </div>
                  </div>

                  <!-- Unidade Funcional -->
                  <div class="flex flex-col">
                    <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                      Unidade Funcional
                      <button @click="resetFiltro('unidade')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                        <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </label>
                    <select v-model="filtroRelatorioUnidade" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                      <option value="Todos">Todos</option>
                      <option value="Neonatologia">Neonatologia</option>
                      <option value="10º NORTE">10º NORTE</option>
                    </select>
                  </div>

                  <!-- Tipo de Precaução -->
                  <div class="flex flex-col">
                    <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                      Tipo de Precaução
                      <button @click="resetFiltro('precaucao')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                        <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </label>
                    <select v-model="filtroRelatorioPrecaucao" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                      <option value="Todos">Todos</option>
                      <option value="P. PADRÃO">P. PADRÃO</option>
                      <option value="P. CONTATO">P. CONTATO</option>
                      <option value="P. CONTATO/AEROSSOL">P. CONTATO/AEROSSOL</option>
                    </select>
                  </div>

                  <!-- Perfil de Resistência -->
                  <div class="flex flex-col">
                    <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                      Perfil de Resistência
                      <button @click="resetFiltro('resistencia')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                        <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </label>
                    <select v-model="filtroRelatorioResistencia" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                      <option value="Todos">Todos</option>
                      <option value="Burkholderia">Burkholderia</option>
                      <option value="Pseudomonas">Pseudomonas</option>
                    </select>
                  </div>

                  <!-- Início da Precaução -->
                  <div class="flex flex-col">
                    <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                      Início da Precaução
                      <button @click="resetFiltro('inicioPrecaucao')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                        <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                        </svg>
                      </button>
                    </label>
                    <div class="flex items-center gap-1">
                      <input v-model="filtroRelatorioDataInicio" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                      <span class="text-slate-400 text-xs">até</span>
                      <input v-model="filtroRelatorioDataFim" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                    </div>
                  </div>
                </div>

                <!-- Botão Imprimir -->
                <button @click="imprimirRelatorio" class="flex items-center gap-2 bg-[#1E3A8A] hover:bg-[#1E3A8A]/90 text-white font-bold px-4 py-2 rounded-xl text-xs transition duration-150 shadow-sm cursor-pointer uppercase tracking-wider">
                  <svg class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z" />
                  </svg>
                  Imprimir
                </button>
              </div>

              <!-- Segunda Linha de Filtros (Campos de Exames adicionados) -->
              <div class="flex flex-wrap items-center gap-4 border-t border-slate-100 pt-3">
                <!-- Solicitação -->
                <div class="flex flex-col">
                  <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                    Solicitação
                    <button @click="resetFiltro('solicitacao')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                      <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                  </label>
                  <div class="flex items-center bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 h-[34px] min-w-[120px]">
                    <input v-model="filtroRelatorioSolicitacao" type="text" placeholder="Inserir Solicitação" class="bg-transparent border-none text-xs font-semibold focus:outline-none text-slate-700 w-full" />
                  </div>
                </div>

                <!-- Data Solicitação -->
                <div class="flex flex-col">
                  <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                    Data Solicitação
                    <button @click="resetFiltro('dataSolicitacao')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                      <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                  </label>
                  <div class="flex items-center gap-1">
                    <input v-model="filtroRelatorioDataSolicitacaoInicio" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                    <span class="text-slate-400 text-xs">até</span>
                    <input v-model="filtroRelatorioDataSolicitacaoFim" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                  </div>
                </div>

                <!-- Data Liberação -->
                <div class="flex flex-col">
                  <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                    Data Liberação
                    <button @click="resetFiltro('dataLiberacao')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                      <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                  </label>
                  <div class="flex items-center gap-1">
                    <input v-model="filtroRelatorioDataLiberacaoInicio" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                    <span class="text-slate-400 text-xs">até</span>
                    <input v-model="filtroRelatorioDataLiberacaoFim" type="date" class="bg-slate-50 border border-slate-200 rounded-xl px-2 py-1 text-xs font-semibold text-slate-700 h-[34px]" />
                  </div>
                </div>

                <!-- Exame Solicitado -->
                <div class="flex flex-col">
                  <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                    Exame Solicitado
                    <button @click="resetFiltro('exameSolicitado')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                      <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                  </label>
                  <select v-model="filtroRelatorioExameSolicitado" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[150px] h-[34px]">
                    <option value="Todos">Todos</option>
                    <option value="UROCULTURA">UROCULTURA</option>
                    <option value="HEMOCULTURA AERÓBICA E FUNGOS">HEMOCULTURA AERÓBICA E FUNGOS</option>
                  </select>
                </div>

                <!-- Material Análise -->
                <div class="flex flex-col">
                  <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                    Material Análise
                    <button @click="resetFiltro('materialAnalise')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                      <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                  </label>
                  <select v-model="filtroRelatorioMaterialAnalise" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                    <option value="Todos">Todos</option>
                    <option value="SANGUE">SANGUE</option>
                    <option value="URINA POR JATO MEDIO">URINA POR JATO MEDIO</option>
                  </select>
                </div>

                <!-- Microrganismo -->
                <div class="flex flex-col">
                  <label class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-1 flex items-center">
                    Microrganismo
                    <button @click="resetFiltro('microrganismo')" class="ml-1 text-slate-400 hover:text-rose-600 transition" title="Limpar Filtro">
                      <svg class="h-3 w-3" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                      </svg>
                    </button>
                  </label>
                  <select v-model="filtroRelatorioMicrorganismo" class="bg-slate-50 border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold focus:outline-none focus:border-indigo-650 cursor-pointer text-slate-700 min-w-[140px] h-[34px]">
                    <option value="Todos">Todos</option>
                    <option value="Burkholderia cepacia">Burkholderia cepacia</option>
                    <option value="Pseudomonas aeruginosa">Pseudomonas aeruginosa</option>
                  </select>
                </div>
              </div>
            </div>
          </section>

          <!-- Tabela de Relatório (Semelhante a exames) -->
          <div class="bg-white rounded-3xl border border-slate-100 shadow-sm overflow-y-auto flex-1 print:border-none print:shadow-none">
            <div v-if="loadingRelatorios" class="h-full flex flex-col justify-center items-center gap-3">
              <div class="animate-spin rounded-full h-10 w-10 border-4 border-indigo-600 border-t-transparent"></div>
              <span class="text-xs font-bold text-slate-500 uppercase tracking-widest">Carregando Relatório...</span>
            </div>
            
            <table v-else class="min-w-full border-separate border-spacing-0 divide-y divide-slate-150">
              <thead class="text-white">
                <tr>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Prontuário</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Paciente</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Unidade Funcional</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Data da Admissão</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Tempo de Internamento</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Início da Precaução</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Término da Precaução</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Perfil de Resistência</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-center text-xs font-bold uppercase tracking-wider">Tipo de Precaução</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-4 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Solicitação</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Data Solicitação</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Data da Liberação</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Exame Solicitado</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Material Análise</th>
                  <th class="sticky top-0 z-10 bg-[#1E3A8A] px-6 py-3.5 text-left text-xs font-bold uppercase tracking-wider">Microrganismo</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100 bg-white">
                <tr 
                  v-for="r in relatoriosFiltrados" 
                  :key="r.prontuario + '-' + r.data_inicio_precaucao"
                  class="hover:bg-slate-50/40 text-slate-700 transition-colors duration-100"
                >
                  <td class="px-4 py-3.5 whitespace-nowrap text-xs font-semibold">{{ r.prontuario }}</td>
                  <td class="px-6 py-3.5 text-xs font-bold whitespace-nowrap text-slate-800">{{ r.paciente }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold text-slate-600">{{ r.unidade_funcional }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold">{{ r.data_admissao }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-bold text-center text-indigo-950">{{ r.tempo_internamento }} dias</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold text-slate-700">{{ r.data_inicio_precaucao }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold text-slate-700">{{ r.data_termino_precaucao || '--' }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-bold text-red-650">{{ r.perfil_resistencia || '--' }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-center text-xs font-black">
                    <span :class="getBadgeClass(r.tipo_precaucao)">{{ r.tipo_precaucao }}</span>
                  </td>
                  <td class="px-4 py-3.5 whitespace-nowrap text-xs font-semibold">{{ r.solicitacao }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold">{{ r.data_solicitacao }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold">{{ r.data_liberacao }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-bold text-slate-700">{{ r.exame_solicitado }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-medium">{{ r.material_analise }}</td>
                  <td class="px-6 py-3.5 whitespace-nowrap text-xs font-semibold text-slate-500">{{ r.microrganismo || '--' }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </main>

      <!-- Footer Rodapé -->
      <footer class="bg-white border-t border-slate-200 px-8 py-4 flex flex-col md:flex-row justify-between items-center gap-4 shrink-0 shadow-inner select-none">
        
        <!-- Última Atualização -->
        <div class="flex items-center gap-2 text-xs font-bold text-slate-500 uppercase">
          <svg class="h-4 w-4 text-slate-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          Última Atualização: {{ activeMenu === 'geral' ? (resumo?.ultima_atualizacao || '--') : (activeMenu === 'exames' ? (resumoExames?.ultima_atualizacao || '--') : (resumoRelatorios?.ultima_atualizacao || '--')) }}
        </div>

        <!-- Métricas Rápidas do Rodapé -->
        <div v-if="activeMenu === 'geral'" class="flex flex-wrap items-center gap-3">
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
            @click="activeMenu === 'geral' ? carregarDados() : (activeMenu === 'exames' ? carregarDadosExames() : (activeMenu === 'status' ? carregarDadosStatus() : carregarDadosRelatorio()))" 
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
import logoVigilancia from './assets/logo_vigilancia.png';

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
  },
  {
    id: 'relatorio',
    label: 'Relatório',
    icon: {
      render: () => h('svg', { class: 'h-6 w-6', fill: 'none', viewBox: '0 0 24 24', stroke: 'currentColor' }, [
        h('path', { 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-width': '2', d: 'M9 17v-2m3 2v-4m3 4v-6m2 10H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z' })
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

// Filters Exames State
const filtroExameSolicitacao = ref('');
const filtroExamePaciente = ref('');
const filtroExameUnidade = ref('Todos');
const filtroExameDataSolicitacaoInicio = ref('');
const filtroExameDataSolicitacaoFim = ref('');
const filtroExameDataLiberacaoInicio = ref('');
const filtroExameDataLiberacaoFim = ref('');
const filtroExameMicrorganismo = ref('Todos');
const filtroExameResistencia = ref('Todos');

// Filters Status State
const filtroStatusUnidade = ref('Todos');

// Filters Relatórios State
const filtroRelatorioPaciente = ref('');
const filtroRelatorioProntuario = ref('');
const filtroRelatorioUnidade = ref('Todos');
const filtroRelatorioPrecaucao = ref('Todos');
const filtroRelatorioResistencia = ref('Todos');
const filtroRelatorioDataInicio = ref('');
const filtroRelatorioDataFim = ref('');
const filtroRelatorioSolicitacao = ref('');
const filtroRelatorioDataSolicitacaoInicio = ref('');
const filtroRelatorioDataSolicitacaoFim = ref('');
const filtroRelatorioDataLiberacaoInicio = ref('');
const filtroRelatorioDataLiberacaoFim = ref('');
const filtroRelatorioExameSolicitado = ref('Todos');
const filtroRelatorioMaterialAnalise = ref('Todos');
const filtroRelatorioMicrorganismo = ref('Todos');

// Core Data
const leitos = ref<any[]>([]);
const resumo = ref<any>(null);
const loading = ref(false);

const exames = ref<any[]>([]);
const resumoExames = ref<any>(null);
const loadingExames = ref(false);

const dataStatus = ref<any>(null);
const loadingStatus = ref(false);

const relatorios = ref<any[]>([]);
const resumoRelatorios = ref<any>(null);
const loadingRelatorios = ref(false);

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

const carregarDadosExames = async () => {
  loadingExames.value = true;
  try {
    const res = await axios.get('/api/exames');
    exames.value = res.data.exames;
    resumoExames.value = res.data.resumo;
  } catch (err) {
    console.error('Falha ao carregar exames:', err);
  } finally {
    loadingExames.value = false;
  }
};

const carregarDadosStatus = async () => {
  loadingStatus.value = true;
  try {
    const res = await axios.get('/api/status');
    dataStatus.value = res.data;
  } catch (err) {
    console.error('Falha ao carregar status:', err);
  } finally {
    loadingStatus.value = false;
  }
};

const carregarDadosRelatorio = async () => {
  loadingRelatorios.value = true;
  try {
    const res = await axios.get('/api/relatorios');
    relatorios.value = res.data.relatorios;
    resumoRelatorios.value = res.data.resumo;
  } catch (err) {
    console.error('Falha ao carregar relatórios:', err);
  } finally {
    loadingRelatorios.value = false;
  }
};

const resetFiltro = (tipo: string) => {
  if (tipo === 'prontuario') filtroRelatorioProntuario.value = '';
  if (tipo === 'paciente') filtroRelatorioPaciente.value = '';
  if (tipo === 'unidade') filtroRelatorioUnidade.value = 'Todos';
  if (tipo === 'precaucao') filtroRelatorioPrecaucao.value = 'Todos';
  if (tipo === 'resistencia') filtroRelatorioResistencia.value = 'Todos';
  if (tipo === 'inicioPrecaucao') {
    filtroRelatorioDataInicio.value = '';
    filtroRelatorioDataFim.value = '';
  }
  if (tipo === 'solicitacao') filtroRelatorioSolicitacao.value = '';
  if (tipo === 'dataSolicitacao') {
    filtroRelatorioDataSolicitacaoInicio.value = '';
    filtroRelatorioDataSolicitacaoFim.value = '';
  }
  if (tipo === 'dataLiberacao') {
    filtroRelatorioDataLiberacaoInicio.value = '';
    filtroRelatorioDataLiberacaoFim.value = '';
  }
  if (tipo === 'exameSolicitado') filtroRelatorioExameSolicitado.value = 'Todos';
  if (tipo === 'materialAnalise') filtroRelatorioMaterialAnalise.value = 'Todos';
  if (tipo === 'microrganismo') filtroRelatorioMicrorganismo.value = 'Todos';
};

const imprimirRelatorio = () => {
  window.print();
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

// Filtered Exames computed property
const examesFiltrados = computed(() => {
  return exames.value.filter(e => {
    // Solicitação
    if (filtroExameSolicitacao.value.trim() !== '') {
      if (!e.solicitacao || !String(e.solicitacao).toLowerCase().includes(filtroExameSolicitacao.value.toLowerCase())) {
        return false;
      }
    }
    // Paciente
    if (filtroExamePaciente.value.trim() !== '') {
      if (!e.paciente || !e.paciente.toLowerCase().includes(filtroExamePaciente.value.toLowerCase())) {
        return false;
      }
    }
    // Unidade Solicitante
    if (filtroExameUnidade.value !== 'Todos') {
      if (!e.unidade_solicitante || !e.unidade_solicitante.toLowerCase().includes(filtroExameUnidade.value.toLowerCase())) {
        return false;
      }
    }
    // Filtros de Data - Solicitação
    if (filtroExameDataSolicitacaoInicio.value) {
      const datePart = e.data_solicitacao.split(' ')[0];
      const [day, month, year] = datePart.split('/');
      const examDate = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroExameDataSolicitacaoInicio.value);
      if (examDate < filterDate) return false;
    }
    if (filtroExameDataSolicitacaoFim.value) {
      const datePart = e.data_solicitacao.split(' ')[0];
      const [day, month, year] = datePart.split('/');
      const examDate = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroExameDataSolicitacaoFim.value);
      if (examDate > filterDate) return false;
    }
    // Filtros de Data - Liberação
    if (filtroExameDataLiberacaoInicio.value) {
      const datePart = e.data_liberacao.split(' ')[0];
      const [day, month, year] = datePart.split('/');
      const examDate = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroExameDataLiberacaoInicio.value);
      if (examDate < filterDate) return false;
    }
    if (filtroExameDataLiberacaoFim.value) {
      const datePart = e.data_liberacao.split(' ')[0];
      const [day, month, year] = datePart.split('/');
      const examDate = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroExameDataLiberacaoFim.value);
      if (examDate > filterDate) return false;
    }
    // Microrganismo
    if (filtroExameMicrorganismo.value !== 'Todos') {
      if (!e.microrganismo || !e.microrganismo.toLowerCase().includes(filtroExameMicrorganismo.value.toLowerCase())) {
        return false;
      }
    }
    // Perfil de Resistência
    if (filtroExameResistencia.value !== 'Todos') {
      if (!e.perfil_resistencia || !e.perfil_resistencia.toLowerCase().includes(filtroExameResistencia.value.toLowerCase())) {
        return false;
      }
    }
    return true;
  });
});

// Filtered Leitos Status computed property
const leitosStatusFiltrados = computed(() => {
  if (!dataStatus.value?.leitos_detalhe) return [];
  return dataStatus.value.leitos_detalhe.filter((item: any) => {
    if (filtroStatusUnidade.value !== 'Todos') {
      return item.enfermaria.toLowerCase().includes(filtroStatusUnidade.value.toLowerCase());
    }
    return true;
  });
});

// Filtered Relatórios computed property
const relatoriosFiltrados = computed(() => {
  return relatorios.value.filter(r => {
    if (filtroRelatorioPaciente.value.trim() !== '') {
      if (!r.paciente || !r.paciente.toLowerCase().includes(filtroRelatorioPaciente.value.toLowerCase())) {
        return false;
      }
    }
    if (filtroRelatorioProntuario.value.trim() !== '') {
      if (!r.prontuario || !r.prontuario.toLowerCase().includes(filtroRelatorioProntuario.value.toLowerCase())) {
        return false;
      }
    }
    if (filtroRelatorioUnidade.value !== 'Todos') {
      if (!r.unidade_funcional || !r.unidade_funcional.toLowerCase().includes(filtroRelatorioUnidade.value.toLowerCase())) {
        return false;
      }
    }
    if (filtroRelatorioPrecaucao.value !== 'Todos') {
      if (!r.tipo_precaucao || !r.tipo_precaucao.toUpperCase().includes(filtroRelatorioPrecaucao.value.toUpperCase())) {
        return false;
      }
    }
    if (filtroRelatorioResistencia.value !== 'Todos') {
      if (!r.perfil_resistencia || !r.perfil_resistencia.toUpperCase().includes(filtroRelatorioResistencia.value.toUpperCase())) {
        return false;
      }
    }
    if (filtroRelatorioDataInicio.value) {
      const [day, month, year] = r.data_inicio_precaucao.split('/');
      const dateVal = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroRelatorioDataInicio.value);
      if (dateVal < filterDate) return false;
    }
    if (filtroRelatorioDataFim.value) {
      const [day, month, year] = r.data_inicio_precaucao.split('/');
      const dateVal = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroRelatorioDataFim.value);
      if (dateVal > filterDate) return false;
    }
    if (filtroRelatorioSolicitacao.value.trim() !== '') {
      if (!r.solicitacao || !String(r.solicitacao).toLowerCase().includes(filtroRelatorioSolicitacao.value.toLowerCase())) {
        return false;
      }
    }
    if (filtroRelatorioDataSolicitacaoInicio.value) {
      const [day, month, year] = r.data_solicitacao.split(' ')[0].split('/');
      const dateVal = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroRelatorioDataSolicitacaoInicio.value);
      if (dateVal < filterDate) return false;
    }
    if (filtroRelatorioDataSolicitacaoFim.value) {
      const [day, month, year] = r.data_solicitacao.split(' ')[0].split('/');
      const dateVal = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroRelatorioDataSolicitacaoFim.value);
      if (dateVal > filterDate) return false;
    }
    if (filtroRelatorioDataLiberacaoInicio.value) {
      const [day, month, year] = r.data_liberacao.split(' ')[0].split('/');
      const dateVal = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroRelatorioDataLiberacaoInicio.value);
      if (dateVal < filterDate) return false;
    }
    if (filtroRelatorioDataLiberacaoFim.value) {
      const [day, month, year] = r.data_liberacao.split(' ')[0].split('/');
      const dateVal = new Date(parseInt(year), parseInt(month) - 1, parseInt(day));
      const filterDate = new Date(filtroRelatorioDataLiberacaoFim.value);
      if (dateVal > filterDate) return false;
    }
    if (filtroRelatorioExameSolicitado.value !== 'Todos') {
      if (!r.exame_solicitado || !r.exame_solicitado.toLowerCase().includes(filtroRelatorioExameSolicitado.value.toLowerCase())) {
        return false;
      }
    }
    if (filtroRelatorioMaterialAnalise.value !== 'Todos') {
      if (!r.material_analise || !r.material_analise.toLowerCase().includes(filtroRelatorioMaterialAnalise.value.toLowerCase())) {
        return false;
      }
    }
    if (filtroRelatorioMicrorganismo.value !== 'Todos') {
      if (!r.microrganismo || !r.microrganismo.toLowerCase().includes(filtroRelatorioMicrorganismo.value.toLowerCase())) {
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
  carregarDadosExames();
  carregarDadosStatus();
  carregarDadosRelatorio();
});
</script>

<style>
@media print {
  aside, header, footer, .print\:hidden {
    display: none !important;
  }
  main {
    padding: 0 !important;
    margin: 0 !important;
    overflow: visible !important;
  }
  body, #app {
    background: white !important;
    overflow: visible !important;
    height: auto !important;
  }
}
</style>
