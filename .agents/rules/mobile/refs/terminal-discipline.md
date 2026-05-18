## 🔥 DIRECTIVE 7: TERMINAL COMMAND DISCIPLINE

### RTK PREFIX ENFORCEMENT (MANDATORY)

**ALL terminal commands MUST be prefixed with `rtk` to save context tokens.**

MUST: Use `rtk` prefix for all commands  
MUST: Use yarn-only (no npm)  
MUST NOT: Omit `rtk` prefix  
NEVER: Use npm or verbose commands  

### ✅ CORRECT vs ❌ WRONG

```bash
# ✅ CORRECT  
rtk yarn start
rtk yarn android  
rtk yarn build:apk
rtk yarn lint

# ❌ WRONG
yarn start          # Missing rtk
npm start           # Using npm
```

**RULE**: All terminal commands MUST start with `rtk`.