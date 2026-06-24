
const API_URL = 'http://localhost:8080/api';

async function testBulkImport() {
    try {
        // 1. Login to get token
        const loginResp = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                email: 'admin@beauty.com',
                password: 'admin123'
            })
        });
        const loginData = await loginResp.json();
        console.log('Login response:', JSON.stringify(loginData, null, 2));
        const token = loginData.data.accessToken;
        console.log('Login successful');

        // 2. Try bulk import with empty string date
        const payload = [
            {
                productId: 1,
                quantity: 1,
                costPrice: 10000,
                variantName: "",
                expiryDate: "", // This is what I suspect is causing the error
                receivedAt: "2026-04-22T19:34"
            }
        ];

        console.log('Sending bulk import request with empty string expiryDate...');
        const resp = await fetch(`${API_URL}/admin/inventory/receipts/bulk`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                Authorization: `Bearer ${token}`
            },
            body: JSON.stringify(payload)
        });
        
        console.log('Response Status:', resp.status);
        const data = await resp.json().catch(() => ({}));
        console.log('Response Data:', JSON.stringify(data, null, 2));
    } catch (error) {
        console.error('Error:', error.message);
    }
}

testBulkImport();
