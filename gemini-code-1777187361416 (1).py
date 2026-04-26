from pyscript import document  # type: ignore

def analyze_budget(event):
    # 1. Վերցնում ենք թվերը (եթե դատարկ է՝ դնում ենք 0)
    inc = float(document.querySelector("#income").value or 0)
    nd = float(document.querySelector("#needs").value or 0)
    wt = float(document.querySelector("#wants").value or 0)

    if inc <= 0: return

    # 2. Հաշվարկներ
    sav = inc - (nd + wt)
    p_nd, p_wt, p_sav = (nd/inc)*100, (wt/inc)*100, (sav/inc)*100

    # 3. Արդյունքների արտացոլում
    document.querySelector("#result").style.display = "block"
    
    def set_stat(id, val, target, high_is_bad=True):
        el = document.querySelector(id)
        el.innerText = f"{val:.1f}%"
        is_good = val <= target if high_is_bad else val >= target
        el.className = "good" if is_good else "bad"

    set_stat("#out-needs", p_nd, 50)
    set_stat("#out-wants", p_wt, 30)
    set_stat("#out-save", p_sav, 20, False)

    # 4. Կարճ խորհուրդներ
    adv = "<strong>💡 Վերլուծություն:</strong><br>"
    if p_nd > 50: adv += "<div class='advice-item'>• Կրճատիր հաստատուն ծախսերը:</div>"
    if p_wt > 30: adv += "<div class='advice-item'>• Շատ ես ծախսում հաճույքների վրա:</div>"
    if p_sav < 20: adv += "<div class='advice-item'>• Քիչ ես խնայում:</div>"
    if not any([p_nd > 50, p_wt > 30, p_sav < 20]):
        adv += "<div class='advice-item good'>• Ամեն ինչ իդեալական է:</div>"

    document.querySelector("#advice-list").innerHTML = adv

    # Save to localStorage
    from pyscript import window  # type: ignore
    window.localStorage.setItem('resultVisible', 'true')
    window.localStorage.setItem('outNeeds', document.querySelector("#out-needs").innerText)
    window.localStorage.setItem('outNeedsClass', document.querySelector("#out-needs").className)
    window.localStorage.setItem('outWants', document.querySelector("#out-wants").innerText)
    window.localStorage.setItem('outWantsClass', document.querySelector("#out-wants").className)
    window.localStorage.setItem('outSave', document.querySelector("#out-save").innerText)
    window.localStorage.setItem('outSaveClass', document.querySelector("#out-save").className)
    window.localStorage.setItem('advice', adv)