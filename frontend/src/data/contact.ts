export interface Contact {
    id: number
    name: string
    birthdate: string
    company: string
}

export function getContacts(sortField: string, sortDir: 'asc' | 'desc', page: number, pageSize: number): Promise<Contact[]> {
    return fetch(`http://localhost:8000/api/contacts?sortBy=${sortField}&sortDir=${sortDir}&page=${page +1}&pageSize=${pageSize}`)
        .then(res => res.json())
        .then(res => {
            return res as Contact[]
        })
}

export function getContactsTotal(): Promise<number> {
    return fetch(`http://127.0.0.1:8000/api/contacts/total`)
        .then(res => res.json())
        .then(res => {
            return res as number
        })
}