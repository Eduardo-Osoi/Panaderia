<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()

const email = ref('admin@horno.mx')
const password = ref('horno2026')
const submitting = ref(false)

async function onSubmit() {
  submitting.value = true
  const ok = await auth.login(email.value, password.value)
  submitting.value = false
  if (ok) router.push({ name: 'dashboard' })
}
</script>

<template>
  <div class="login-page">
    <div class="login-visual">
      <div class="visual-inner">
        <div class="brand-mark">HORNO</div>
        <p class="brand-tag">Sistema de gestión para panaderías</p>
        <div class="loaf-grid">
          <div class="loaf" v-for="n in 6" :key="n" :style="{ animationDelay: `${n * 0.12}s` }" />
        </div>
        <p class="visual-quote">
          "Del mostrador al horno, todo tu negocio en un solo lugar."
        </p>
      </div>
    </div>

    <div class="login-form-wrap">
      <form class="login-card card" @submit.prevent="onSubmit">
        <h1>Bienvenido de nuevo</h1>
        <p class="subtitle">Inicia sesión para abrir el turno de hoy.</p>

        <label class="field">
          <span>Correo</span>
          <input v-model="email" type="email" class="input" placeholder="tucorreo@horno.mx" required />
        </label>

        <label class="field">
          <span>Contraseña</span>
          <input v-model="password" type="password" class="input" placeholder="••••••••" required />
        </label>

        <p v-if="auth.error" class="error-msg">{{ auth.error }}</p>

        <button class="btn btn-primary submit-btn" type="submit" :disabled="submitting">
          {{ submitting ? 'Entrando…' : 'Entrar' }}
        </button>

        <div class="hint">
          <b>Demo:</b> admin@horno.mx · horno2026
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.login-page {
  min-height: 100vh;
  display: grid;
  grid-template-columns: 1.1fr 1fr;
}
@media (max-width: 860px) {
  .login-page { grid-template-columns: 1fr; }
  .login-visual { display: none; }
}

.login-visual {
  background: linear-gradient(160deg, var(--crust) 0%, #3a2417 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 48px;
  position: relative;
  overflow: hidden;
}
.visual-inner { max-width: 420px; color: var(--masa); position: relative; z-index: 1; }
.brand-mark {
  font-family: var(--font-display);
  font-weight: 800;
  font-size: 2.6rem;
  letter-spacing: 0.12em;
  color: var(--miel-soft);
}
.brand-tag { color: #d8c3ac; margin-top: 6px; font-size: 1rem; }

.loaf-grid {
  display: flex;
  gap: 10px;
  margin: 36px 0;
}
.loaf {
  width: 34px;
  height: 54px;
  background: linear-gradient(180deg, var(--miel) 0%, var(--ember) 100%);
  border-radius: 16px 16px 6px 6px;
  animation: rise 2.4s ease-in-out infinite;
  opacity: 0.9;
}
@keyframes rise {
  0%, 100% { transform: translateY(0) scaleY(1); }
  50% { transform: translateY(-6px) scaleY(1.05); }
}
@media (prefers-reduced-motion: reduce) {
  .loaf { animation: none; }
}

.visual-quote {
  font-family: var(--font-display);
  font-size: 1.3rem;
  line-height: 1.5;
  color: var(--masa);
  border-left: 3px solid var(--ember);
  padding-left: 16px;
  margin-top: 20px;
}

.login-form-wrap {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 32px;
}

.login-card {
  width: 100%;
  max-width: 380px;
  padding: 36px;
}
.login-card h1 { font-size: 1.7rem; }
.subtitle { color: var(--trigo); margin: 8px 0 24px; font-size: 0.92rem; }

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 16px;
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--crust-soft);
}

.submit-btn { width: 100%; padding: 12px; margin-top: 6px; }

.error-msg {
  background: var(--paprika-soft);
  color: var(--paprika);
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.82rem;
  margin: 4px 0 12px;
}

.hint {
  margin-top: 18px;
  font-size: 0.78rem;
  color: var(--trigo);
  text-align: center;
}
</style>
