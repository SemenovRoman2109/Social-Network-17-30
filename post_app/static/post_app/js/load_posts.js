let page = 1;
const loadPostLine = document.getElementById('loadPostLine')
const content = document.querySelector(".content")
const postList = document.getElementById("postList")

const observer = new IntersectionObserver(async (entries)=>{
    if (entries[0].isIntersecting){
        page += 1
        const response = await fetch(`${loadPostLine.dataset.url}?page=${page}`, {
            headers: {"X-Requested-With": "XMLHttpRequest"},
        })
        const data = await response.json()
        if (data.success){
            loadPostLine.insertAdjacentHTML('beforebegin', data.html)
        }else{
            observer.disconnect()
        }
    }
}, {
    root: content,
    rootMargin: '200px'
})

observer.observe(loadPostLine)

// const observer = new IntersectionObserver(async (entries)=>{КОД}, {rootMargin: "200px"})
//  - створює об'єкт, що буде виконувати код кожен раз коли вказаний елемент видно на екрані

// observer.observe(елемент) - вказує за яким елементом стежить observer
// entries[0].isIntersecting - в середині функції, перевіряє чи видно елемент

// Якщо на сторінці скролиться не body а контейнер біля rootMargin потрібно вказати -> root: цей_контейнер

// observer.disconnect() - зупиняє відстежування за елементами

// елемент.insertAdjacentHTML('beforebegin', "html код") - вставляє html код перед елементом на сторінці 
//  ( замість 'beforebegin' можна вставити після або всередину елемента )