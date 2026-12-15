const listSectionButtons = document.querySelectorAll('.open-section-button')
const friendsHome = document.querySelector("#friendsHome")
const friendsSection = document.querySelector("#friendsSection")
const friendsSectionTitle = document.querySelector("#fiendsSectionTitle")
const firendsSectionList = document.querySelector('#firendsSectionList')
const friendsLoadLine = document.querySelector('#friendsLoadLine')
const content = document.querySelector(".content")

let currentSection = ''
let currentPage = 1
let isLoading = false
let hasNext = false

titles = {
    requests: "Запити",
    recommendations: "Рекомендації",
    friends: "Друзі",
}

async function loadUsers(){
    isLoading= true
    const response = await fetch(`/friends/get/?page=${currentPage}&section=${currentSection}`, {
        headers: {"X-Requested-With": "XMLHttpRequest"}
        
    })
    const data = await response.json()
    hasNext = data.has_next
    if (data.success){
        firendsSectionList.insertAdjacentHTML("beforeend", data.html )
        createDeleteButtonEvent()
    }
    isLoading=false
    if (isLineVisible() && hasNext){
        currentPage += 1
        await loadUsers()
    }
}

function isLineVisible(){
    const rectLine = friendsLoadLine.getBoundingClientRect()
    const documentBottom = content ? content.getBoundingClientRect().bottom : window.innerWidth
    return rectLine.top <= documentBottom + 150
}



async function openSection(section) {
    currentSection = section
    currentPage = 1
    hasNext = false
    friendsHome.style.display = 'none'
    friendsSection.style.display = "block"
    friendsSectionTitle.textContent = titles[section]
    firendsSectionList.innerHTML = ""
    await loadUsers()
}

listSectionButtons.forEach((button)=> {
    button.addEventListener('click', async ()=>{
        await openSection(button.dataset.sectionLink)
    })
})

const backHomeButton = document.querySelector("#friendsBackHome")

backHomeButton.addEventListener('click', ()=>{
    friendsHome.style.display = 'block'
    friendsSection.style.display = "none"
})

const observer = new IntersectionObserver(async (entries)=>{
    if (entries[0].isIntersecting && isLoading==false && hasNext ){
        currentPage += 1
        await loadUsers()
    }
}, {
    root: content,
    rootMargin: '200px'
})

observer.observe(friendsLoadLine)
