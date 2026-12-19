import {strict as assert} from 'node:assert'
import {writeFileSync} from 'node:fs'
const fetch=(url,options)=>globalThis.fetch('http://127.0.0.1:3456'+url,options)
const html=await (await fetch('/')).text()
const rings={},brief={elements:{}},sample={},notice={},view={},historyRows={},scrollTo=()=>{}
for(const k of ['product','audience','budget','benefit'])brief.elements[k]={}
const FormData=class{constructor(){return Object.entries(inputs)}}
let inputs
await eval('(async()=>{'+html.split('<script>')[1].split('</script>')[0]+
`
sample.onclick()
inputs={goal:'Leads',...Object.fromEntries(Object.entries(brief.elements).map(([k,v])=>[k,v.value]))}
await brief.onsubmit({preventDefault(){},target:{querySelector(){return {}}}})
assert.match(view.innerHTML,/12,500/)
assert.equal((await fetch('/api/campaigns')).status,403)
key='demo'
await refresh()
assert.match(historyRows.innerHTML,/UAF/)
const r=rows[0]
await refresh({id:r.id,archived:true})
assert.match(historyRows.innerHTML,/Restore/)
await refresh({id:r.id,archived:false})
assert.equal(rows[0].archived,false)
const other=await api('campaigns',{...inputs,budget:4000,audience:'B2B founders'})
assert.equal(other.channels[0][0],'LinkedIn')
assert.equal(other.channels.length,1)
await assert.rejects(api('campaigns',{...inputs,budget:-1}))
writeFileSync('example.json',JSON.stringify([r,other]))
console.log('Passed UI handlers, API, validation, history, archive, restore and segment change')
})()`)
