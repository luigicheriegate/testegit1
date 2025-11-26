from checkout import load_catalog, Checkout


def demo():
	catalog = load_catalog()
	co = Checkout(catalog)
	# Adiciona alguns itens de demonstração
	co.add_item('001', 4)
	co.add_item('002', 3)
	co.add_item('003', 1)
	print(co.receipt())


if __name__ == '__main__':
	demo()
